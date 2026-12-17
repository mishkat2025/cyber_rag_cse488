import { useEffect, useRef, useState } from 'react'
import { INDEX_NAMES, modelName, ms } from '../format.js'
import Answer from './Answer.jsx'
import { Send } from './Icons.jsx'

const EXAMPLES = [
  'Why is escaping user input myself not a reliable defense against SQL injection?',
  'Which groups use PowerShell, and what for?',
  'Who must approve a penetration test that the IT team does not know about?',
  'What CVSS base score was assigned to CVE-2024-3094?',
]

function Waiting({ entry }) {
  const [seconds, setSeconds] = useState(0)
  useEffect(() => {
    const timer = setInterval(() => setSeconds(Math.round((Date.now() - entry.started) / 1000)), 500)
    return () => clearInterval(timer)
  }, [entry.started])
  return (
    <p className="waiting">
      <i aria-hidden="true" />
      <span role="status">
        {entry.loaded ? 'Finding sources and writing the answer…' : `Loading ${modelName(entry.body.llm)}, then answering…`}
      </span>{' '}
      {seconds > 0 && `${seconds} s`}
    </p>
  )
}

export default function Chat({ topbar, entries, selectedId, marked, pending, problem, maxChars, onAsk, onRetry, onSelect, onCite }) {
  const [text, setText] = useState('')
  const last = useRef(null)
  const input = useRef(null)
  const empty = !entries.length
  const ready = Boolean(text.trim()) && !pending && !problem

  useEffect(() => { last.current?.scrollIntoView({ block: 'start' }) }, [entries.length])

  const submit = (e) => {
    e.preventDefault()
    if (!ready) return
    onAsk(text.trim())
    setText('')
  }

  return (
    <main className={`chat ${empty ? 'empty' : ''}`}>
      {topbar}
      {empty && (
        <div className="welcome">
          <h2>Ask a cybersecurity question</h2>
        </div>
      )}
      {!empty && (
        <div className="thread">
          {entries.map((e, i) => (
            <article key={e.id} ref={i === entries.length - 1 ? last : null}>
              <h2 className="question">{e.question}</h2>
              {e.status === 'pending' && <Waiting entry={e} />}
              {e.status === 'error' && (
                <div className="notice error" role="alert">
                  <p><strong>No answer</strong> {e.error}</p>
                  <button onClick={() => onRetry(e)} disabled={pending || Boolean(problem)}>Ask again</button>
                </div>
              )}
              {e.status === 'done' && (
                <>
                  <Answer response={e.response} marked={marked?.entryId === e.id ? marked.n : null}
                          onCite={(n) => onCite(e.id, n)} />
                  <p className="made-by">
                    <span>{modelName(e.response.settings.llm)}, {INDEX_NAMES[e.response.settings.index_used]} index, {ms(e.response.timings_ms.total)}</span>
                    {e.id !== selectedId && <button className="plain" onClick={() => onSelect(e.id)}>Show its sources</button>}
                  </p>
                </>
              )}
            </article>
          ))}
        </div>
      )}
      <form className="composer" onSubmit={submit} onClick={(e) => e.target === e.currentTarget && input.current.focus()}>
        <label htmlFor="question" className="hidden">Your question</label>
        <textarea id="question" ref={input} rows="1" maxLength={maxChars} value={text} autoFocus placeholder="Ask CyberRAG"
                  onChange={(e) => setText(e.target.value)}
                  onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey && !e.nativeEvent.isComposing) submit(e) }} />
        <button className="send" disabled={!ready} aria-label={pending ? 'Answering' : 'Ask'}><Send /></button>
      </form>
      {empty && (
        <ul className="examples">
          {EXAMPLES.map((q) => (
            <li key={q}><button onClick={() => { setText(q); input.current.focus() }}>{q}</button></li>
          ))}
        </ul>
      )}
      <footer>
        <p className={problem ? 'warn' : ''}>{problem ?? 'Answers come only from NIST, OWASP and MITRE ATT&CK. Each question is answered on its own.'}</p>
        <p>© 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.
          {' '}OWASP Cheat Sheet Series: CC BY-SA 4.0. NIST publications: public domain in the US.</p>
      </footer>
    </main>
  )
}
