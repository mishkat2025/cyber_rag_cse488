import { INDEX_NAMES, modelName, ms } from '../format.js'

const RETRIEVAL = {
  embed: 'Embed the question', dense_search: 'Index search', bm25: 'Keyword search (BM25)',
  fusion: 'Combine both lists', rerank: 'Re-rank',
}
const WRITING = { llm_load: 'Load the model, or wait for it', llm: 'Write the answer' }
const DEVICES = { cuda: 'NVIDIA GPU (CUDA)', mps: 'Apple GPU (MPS)', cpu: 'CPU' }

function Steps({ title, names, timings }) {
  const steps = Object.keys(names).filter((s) => timings[s] !== undefined)
  const total = steps.reduce((sum, s) => sum + timings[s], 0)
  const longest = Math.max(...steps.map((s) => timings[s]), 0.01)
  return (
    <table className="steps">
      <caption>{title} <span>{ms(total)}</span></caption>
      <tbody>
        {steps.map((s) => (
          <tr key={s}>
            <th scope="row">{names[s]}</th>
            <td className="bar"><span style={{ width: `${(timings[s] / longest) * 100}%` }} /></td>
            <td>{ms(timings[s])}</td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}

function IndexCheck({ response: r, name }) {
  const check = r.index_check
  if (r.exact_fallback) return <p>Exact search used, because a filter was on. There is nothing to compare.</p>
  if (!check) return <p>Off. Turn on “Index check” in the settings.</p>
  return (
    <>
      <p>Overlap with the exact top {check.of}: <strong>{check.overlap} of {check.of}</strong></p>
      <div className="overlap" aria-hidden="true">
        {Array.from({ length: check.of }, (_, i) => <i key={i} data-on={i < check.overlap} />)}
      </div>
      <p>{name} took {ms(check.index_ms)}, exact search {ms(check.flat_ms)}.</p>
    </>
  )
}

export default function Diagnostics({ response: r, cacheAvailable }) {
  const { settings: s, diagnostics: d } = r
  const name = INDEX_NAMES[s.index_used]
  const filters = [s.sources, s.doc_id && [s.doc_id], s.attack_types, s.tactics].filter(Boolean).map((f) => f.join(', '))
  const facts = [
    ['Index used', s.index_used === s.index_type && s.index_param ? `${name}, ${s.index_param} ${s.index_value}` : name],
    ['Filters', filters.join('\n') || 'None'],
    ['Children fetched', d.children_fetched],
    ['Parents re-ranked', d.parents_reranked || 'Off'],
    ['Parents given to the model', r.passages.length],
    ['Model', modelName(s.llm)],
    ['Search runs on', DEVICES[d.device] ?? d.device],
    ['Embedding set', s.embedding_set],
    ['Answer cache', cacheAvailable ? (r.cache_hit ? 'Hit' : 'Miss') : 'Not built yet'],
  ]
  return (
    <div className="diagnostics">
      <p className="total">{ms(r.timings_ms.total)} <span>in total</span></p>
      <Steps title="Find the sources" names={RETRIEVAL} timings={r.timings_ms} />
      <Steps title="Answer" names={WRITING} timings={r.timings_ms} />
      <section>
        <h3>Index check</h3>
        <IndexCheck response={r} name={name} />
      </section>
      <dl className="facts">{facts.map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
    </div>
  )
}
