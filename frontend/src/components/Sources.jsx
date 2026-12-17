import { useEffect, useRef, useState } from 'react'
import { getParent } from '../api.js'

function Score({ name, unit, value, digits, missing }) {
  return (
    <div>
      <dt>{name} <small>{unit}</small></dt>
      <dd>{value === null ? <span className="none">{missing}</span> : value.toFixed(digits)}</dd>
    </div>
  )
}

function FullSource({ id, onClose }) {
  const dialog = useRef(null)
  const [state, setState] = useState({})
  useEffect(() => { if (!dialog.current.open) dialog.current.showModal() }, [])
  useEffect(() => {
    let current = true
    getParent(id).then((parent) => current && setState({ parent }), (e) => current && setState({ error: e.message }))
    return () => { current = false }
  }, [id])

  const p = state.parent
  const facts = p ? [
    ['Section', p.source === 'MITRE' ? null : p.section_paths?.join('\n')],
    ['ATT&CK ID', p.attack_id], ['Type', p.category], ['Publication', p.pub_number], ['Date', p.date], ['Part', p.part],
    ['Domains', p.domains?.join(', ')], ['Tactics', p.tactics?.join(', ')], ['Platforms', p.platforms?.join(', ')],
    ['Tokens', p.n_tokens], ['Passage ID', p.parent_id],
  ].filter(([, v]) => v) : []

  return (
    <dialog ref={dialog} onClose={onClose} onClick={(e) => e.target === dialog.current && dialog.current.close()}>
      <div className="sheet">
        <header>
          <h2>{p ? p.title : 'Full source'}</h2>
          <button onClick={() => dialog.current.close()}>Close</button>
        </header>
        {state.error && <p className="notice error" role="alert">{state.error}</p>}
        {!p && !state.error && <p role="status">Loading…</p>}
        {p && (
          <>
            <dl className="facts">{facts.map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
            <p><a href={p.url} target="_blank" rel="noreferrer">Open the original at {new URL(p.url).hostname}</a></p>
            <p className="passage">{p.text}</p>
          </>
        )}
      </div>
    </dialog>
  )
}

function Card({ p, settings, marked, onFull }) {
  const card = useRef(null)
  const [open, setOpen] = useState(false)
  const long = p.text.length > 420
  useEffect(() => {
    if (!marked) return
    card.current.scrollIntoView({ block: 'start' })
    card.current.focus({ preventScroll: true })
  }, [marked])

  const { category, tactics, platforms } = p.metadata
  return (
    <li ref={card} tabIndex={-1} className="card" data-source={p.source} data-cited={p.cited} data-marked={Boolean(marked)}>
      <header>
        <span className="number">{p.n}</span>
        <div>
          <h3>{p.title}</h3>
          <p className="place">{p.attack_id ? `${p.attack_id}, ${category}` : p.section}</p>
        </div>
      </header>
      <p className="origin">
        <span className="badge">{p.source}</span>
        <span>{p.date ?? 'No date'}</span>
        <a href={p.url} target="_blank" rel="noreferrer">Original</a>
        <span className="status">{p.cited ? 'Cited' : 'Retrieved, not cited'}</span>
      </p>
      <dl className="scores">
        <Score name="Similarity" unit="(cosine)" value={p.cosine} digits={3} missing="none" />
        <Score name="Keywords" unit="(BM25)" value={p.bm25} digits={1} missing={settings.use_hybrid ? 'not in top 40' : 'off'} />
        <Score name="Re-rank" unit="(score)" value={p.rerank} digits={2} missing="off" />
      </dl>
      <p className={`passage ${long && !open ? 'short' : ''}`}><mark>{p.text}</mark></p>
      {p.trimmed && <p className="note">Shortened to fit the model. This is exactly what it read.</p>}
      {tactics.length > 0 && <p className="note">Tactics: {tactics.join(', ')}</p>}
      {platforms.length > 0 && <p className="note">Platforms: {platforms.join(', ')}</p>}
      <p className="actions">
        {long && (
          <button className="plain" aria-expanded={open} onClick={() => setOpen(!open)}>
            {open ? 'Show less' : 'Show all the text'}
          </button>
        )}
        <button className="plain" onClick={() => onFull(p.parent_id)}>View full source</button>
      </p>
    </li>
  )
}

export default function Sources({ response, marked }) {
  const [full, setFull] = useState(null)
  return (
    <>
      <ol className="cards">
        {response.passages.map((p) => (
          <Card key={p.n} p={p} settings={response.settings} marked={marked?.n === p.n ? marked : null} onFull={setFull} />
        ))}
      </ol>
      {full && <FullSource id={full} onClose={() => setFull(null)} />}
    </>
  )
}
