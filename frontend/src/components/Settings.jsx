import { INDEX_NAMES } from '../format.js'
import { LeftPanel, Pencil } from './Icons.jsx'

const INDEX_HELP = {
  flat: 'Compares the question with every passage. Always exact.',
  ivf: 'Searches only the nearest groups of passages.',
  ivfpq: 'Compressed passages: a much smaller index, ranked by the compressed codes.',
  hnsw: 'Walks a network of similar passages.',
}
const PARAM_NAMES = { nprobe: 'Groups searched (nprobe)', efSearch: 'Search width (efSearch)' }

const docLabel = (d) => `${d.title} (${d.doc_id})`

export function defaultSettings(config) {
  const d = config.defaults
  return {
    llm: config.llms.find((m) => m.default).id,
    k: d.k,
    index_type: d.index_type,
    params: Object.fromEntries(config.indexes.filter((i) => i.param).map((i) => [i.type, i.default])),
    sources: config.filters.sources,
    document: '',
    attack_types: [],
    tactics: [],
    use_hybrid: d.use_hybrid,
    use_rerank: d.use_rerank,
    index_check: true,
  }
}

const offered = (s, config) => config.filters.documents.filter((d) => s.sources.includes(d.source))
const chosenDoc = (s, config) => offered(s, config).find((d) => docLabel(d) === s.document)
// All object types ticked is the same as none: nothing is filtered out
const chosenTypes = (s, config) => (s.attack_types.length < config.filters.attack_types.length ? s.attack_types : [])
const mitreFilters = (s, config) => (
  s.sources.includes('MITRE') && !s.document ? chosenTypes(s, config).length + s.tactics.length : 0)
const filtered = (s, config) => s.sources.length < config.filters.sources.length || s.document !== '' || mitreFilters(s, config) > 0

/** Why these settings cannot be used, or null. */
export function settingsProblem(s, config) {
  if (!s.sources.length) return 'Select at least one source in the settings.'
  if (s.document && !chosenDoc(s, config)) return 'Pick a document from the list, or clear the document field.'
  return null
}

/** The body of POST /ask. Filters that change nothing are left out. */
export function toRequest(question, s, config) {
  const index = config.indexes.find((i) => i.type === s.index_type)
  const body = {
    question, llm: s.llm, k: s.k, index_type: s.index_type,
    use_hybrid: s.use_hybrid, use_rerank: s.use_rerank, index_check: s.index_check,
  }
  if (index.param) body[index.param] = s.params[s.index_type]
  if (s.sources.length < config.filters.sources.length) body.sources = s.sources
  if (s.document) body.doc_id = chosenDoc(s, config).doc_id
  if (mitreFilters(s, config)) {
    if (chosenTypes(s, config).length) body.attack_types = s.attack_types
    if (s.tactics.length) body.tactics = s.tactics
  }
  return body
}

/** Slider positions: 1, 2, 4, 8 … up to the largest allowed value. */
function steps(max) {
  const out = []
  for (let v = 1; v <= max; v *= 2) out.push(v)
  return out
}

function Checks({ legend, options, chosen, onChange, className = '' }) {
  const toggle = (option, on) => onChange(options.filter((o) => (o === option ? on : chosen.includes(o))))
  return (
    <fieldset className={`checks ${className}`}>
      <legend>{legend}</legend>
      {options.map((o) => (
        <label key={o} data-source={o}>
          <input type="checkbox" checked={chosen.includes(o)} onChange={(e) => toggle(o, e.target.checked)} />
          {o}
        </label>
      ))}
    </fieldset>
  )
}

function Switch({ label, help, checked, onChange }) {
  return (
    <label className="switch">
      <input type="checkbox" role="switch" checked={checked} onChange={(e) => onChange(e.target.checked)} />
      <span>{label}<small>{help}</small></span>
    </label>
  )
}

export default function Settings({ config, settings: s, onChange, problem, hidden, onHide, onNewChat, canClear }) {
  const set = (change) => onChange({ ...s, ...change })
  const index = config.indexes.find((i) => i.type === s.index_type)
  const values = index.param ? steps(index.max) : []
  const value = s.params[s.index_type]
  const changeSources = (sources) => {
    const doc = chosenDoc(s, config)
    set({ sources, document: doc && !sources.includes(doc.source) ? '' : s.document })
  }

  return (
    <aside className="settings" aria-label="Settings" hidden={hidden}>
      <header>
        <h1 className="wordmark">CyberRAG</h1>
        <button className="icon" aria-label="Hide settings" title="Hide settings" onClick={onHide}><LeftPanel /></button>
      </header>
      <button className="new-chat" onClick={onNewChat} disabled={!canClear}><Pencil /> New chat</button>
      <div className="settings-body">
        <div className="field">
          <label htmlFor="k">Sources given to the model <output>{s.k}</output></label>
          <input id="k" type="range" min="1" max={config.limits.k_max} value={s.k}
                 onChange={(e) => set({ k: Number(e.target.value) })} />
        </div>

        <div className="field">
          <label htmlFor="index">Search index</label>
          <select id="index" value={s.index_type} onChange={(e) => set({ index_type: e.target.value })}>
            {config.indexes.map((i) => <option key={i.type} value={i.type}>{INDEX_NAMES[i.type]}</option>)}
          </select>
          <p className="note">{INDEX_HELP[s.index_type]}</p>
          {index.param && (
            <>
              <label htmlFor="param">{PARAM_NAMES[index.param]} <output>{value}</output></label>
              <input id="param" type="range" min="0" max={values.length - 1} value={values.indexOf(value)}
                     aria-valuetext={String(value)}
                     onChange={(e) => set({ params: { ...s.params, [s.index_type]: values[e.target.value] } })} />
            </>
          )}
          {index.type !== 'flat' && filtered(s, config) && (
            <p className="note">A filter is on, so exact search is used instead of {INDEX_NAMES[s.index_type]}.</p>
          )}
        </div>

        <div className="field">
          <Switch label="Keyword search" help="Adds BM25, good for IDs such as T1059" checked={s.use_hybrid}
                  onChange={(v) => set({ use_hybrid: v })} />
          <Switch label="Re-ranking" help="A second model sorts the best 20" checked={s.use_rerank}
                  onChange={(v) => set({ use_rerank: v })} />
          <Switch label="Index check" help="Compares the index with exact search" checked={s.index_check}
                  onChange={(v) => set({ index_check: v })} />
        </div>

        <Checks legend="Search in" className="sources" options={config.filters.sources} chosen={s.sources}
                onChange={changeSources} />

        <div className="field">
          <label htmlFor="document">Only one document</label>
          <input id="document" type="search" list="documents" value={s.document} autoComplete="off"
                 placeholder="Type part of a title" onChange={(e) => set({ document: e.target.value })} />
          <datalist id="documents">
            {offered(s, config).map((d) => <option key={d.doc_id} value={docLabel(d)} />)}
          </datalist>
        </div>

        {s.sources.includes('MITRE') && !s.document && (
          <details>
            <summary>MITRE ATT&amp;CK filters{mitreFilters(s, config) ? ` (${mitreFilters(s, config)})` : ''}</summary>
            <p className="note">These limit MITRE passages only.</p>
            <Checks legend="Object type" options={config.filters.attack_types} chosen={s.attack_types}
                    onChange={(v) => set({ attack_types: v })} />
            <Checks legend="Tactic" options={config.filters.tactics} chosen={s.tactics}
                    onChange={(v) => set({ tactics: v })} />
          </details>
        )}

        {problem && <p className="note warn" role="alert">{problem}</p>}
        <button className="plain" onClick={() => onChange({ ...defaultSettings(config), llm: s.llm })}>Reset settings</button>
      </div>
    </aside>
  )
}
