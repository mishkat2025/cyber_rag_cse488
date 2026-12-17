import { useEffect, useRef, useState } from 'react'
import { INDEX_NAMES, modelName, ms } from '../format.js'
import Answer from './Answer.jsx'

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
      <span role="status">
        {entry.loaded ? 'Finding sources and writing the answer…' : `Loading ${modelName(entry.body.llm)}, then answering…`}
      </span>{' '}
      {seconds > 0 && `${seconds} s`}
    </p>
  )
}

export default function Chat({ entries, selectedId, marked, pending, problem, maxChars, model, onAsk, onRetry, onSelect, onCite }) {
  const [text, setText] = useState('')
  const last = useRef(null)
  const input = useRef(null)
  const ready = Boolean(text.trim()) && !pending && !problem

  useEffect(() => { last.current?.scrollIntoView({ block: 'start' }) }, [entries.length])

  const submit = (e) => {
    e.preventDefault()
    if (!ready) return
    onAsk(text.trim())
    setText('')
  }

  return (
    <main className="chat">
      <div className="thread">
        {!entries.length && (
          <div className="welcome">
            <h2>Ask a cybersecurity question</h2>
            <p>Answers come only from NIST publications, OWASP cheat sheets and MITRE ATT&amp;CK. Each statement points to
              the passage it came from. If the sources do not hold the answer, it says so.</p>
            <ul>
              {EXAMPLES.map((q) => (
                <li key={q}>
                  <button className="plain" onClick={() => { setText(q); input.current.focus() }}>{q}</button>
                </li>
              ))}
            </ul>
          </div>
        )}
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
      <form className="composer" onSubmit={submit}>
        <label htmlFor="question" className="hidden">Your question</label>
        <textarea id="question" ref={input} rows="2" maxLength={maxChars} value={text} autoFocus
                  placeholder="Ask about a control, an attack technique or a secure coding practice"
                  onChange={(e) => setText(e.target.value)}
                  onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey && !e.nativeEvent.isComposing) submit(e) }} />
        <button className="primary" disabled={!ready}>{pending ? 'Answering…' : 'Ask'}</button>
        <p className={`note ${problem ? 'warn' : ''}`}>
          {problem ?? `Answered by ${model}. Each question is answered on its own: earlier ones are not used.`}
        </p>
      </form>
    </main>
  )
}
