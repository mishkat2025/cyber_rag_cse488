import { useCallback, useEffect, useRef, useState } from 'react'
import { ask, getConfig, getHealth } from './api.js'
import Chat from './components/Chat.jsx'
import { Close, LeftPanel, RightPanel } from './components/Icons.jsx'
import ModelPicker from './components/ModelPicker.jsx'
import Settings, { defaultSettings, settingsProblem, toRequest } from './components/Settings.jsx'
import Sources from './components/Sources.jsx'
import Diagnostics from './components/Diagnostics.jsx'

// On narrow screens the side panels lie over the chat, so they start closed (same width as in styles.css)
const NARROW = window.matchMedia('(max-width: 1060px)')
const narrow = () => NARROW.matches

export default function App() {
  const [config, setConfig] = useState(null)
  const [configError, setConfigError] = useState(null)
  const [health, setHealth] = useState(null)
  const [settings, setSettings] = useState(null)
  const [entries, setEntries] = useState([])          // one per question, oldest first
  const [selectedId, setSelectedId] = useState(null)  // the question whose evidence is shown
  const [marked, setMarked] = useState(null)          // the source highlighted by a click on a citation
  const [tab, setTab] = useState('sources')
  const [left, setLeft] = useState(() => !narrow())
  const [right, setRight] = useState(() => !narrow())
  const nextId = useRef(1)
  const evidence = useRef(null)

  const checkHealth = useCallback(() => getHealth().then(setHealth, () => setHealth(null)), [])

  const connect = useCallback(async () => {
    setConfigError(null)
    try {
      const c = await getConfig()
      setConfig(c)
      setSettings((s) => s ?? defaultSettings(c))
      checkHealth()
    } catch (e) {
      setConfigError(e.message)
    }
  }, [checkHealth])

  useEffect(() => { connect() }, [connect])

  useEffect(() => {                                   // the window was made narrower or wider
    const adapt = () => { setLeft(!narrow()); setRight(!narrow()) }
    NARROW.addEventListener('change', adapt)
    return () => NARROW.removeEventListener('change', adapt)
  }, [])

  useEffect(() => {                                   // LM Studio may be started or stopped while the page is open
    if (!config) return
    const timer = setInterval(checkHealth, 30000)
    window.addEventListener('focus', checkHealth)
    return () => { clearInterval(timer); window.removeEventListener('focus', checkHealth) }
  }, [config, checkHealth])

  useEffect(() => {                                   // a new view starts at the top, unless a source is marked
    if (!marked) evidence.current?.scrollTo(0, 0)
  }, [tab, selectedId, marked])

  const send = async (question, body) => {
    const id = nextId.current++
    const update = (change) => setEntries((all) => all.map((e) => (e.id === id ? { ...e, ...change } : e)))
    const loaded = health?.llms.find((m) => m.id === body.llm)?.loaded ?? true
    setEntries((all) => [...all, { id, question, body, loaded, status: 'pending', started: Date.now() }])
    setSelectedId(id)
    setMarked(null)
    try {
      update({ status: 'done', response: await ask(body) })
    } catch (e) {
      update({ status: 'error', error: e.message })
    }
    checkHealth()
  }

  const showSource = (entryId, n) => {
    setSelectedId(entryId)
    setTab('sources')
    setRight(true)
    setMarked({ entryId, n, at: Date.now() })         // a new object, so a second click scrolls again
  }

  const showEvidence = (entryId) => {
    setSelectedId(entryId)
    setMarked(null)
    setRight(true)
  }

  const newChat = () => {
    setEntries([])
    setSelectedId(null)
    setMarked(null)
    setTab('sources')
    if (narrow()) setLeft(false)
  }

  if (!config) {
    return (
      <main className="connect">
        <h1 className="wordmark">CyberRAG</h1>
        {configError
          ? <><p role="alert">{configError}</p><button className="primary" onClick={connect}>Try again</button></>
          : <p role="status">Connecting to the backend…</p>}
      </main>
    )
  }

  const selected = entries.find((e) => e.id === selectedId)
  const response = selected?.response
  const pending = entries.some((e) => e.status === 'pending')
  const problem = settingsProblem(settings, config)

  return (
    <div className="app">
      <Settings config={config} settings={settings} onChange={setSettings} problem={problem} hidden={!left}
                onHide={() => setLeft(false)} onNewChat={newChat} canClear={entries.length > 0 && !pending} />
      <Chat topbar={(
              <div className="topbar">
                {!left && (
                  <button className="icon" aria-label="Show settings" title="Show settings" onClick={() => setLeft(true)}><LeftPanel /></button>
                )}
                <ModelPicker llms={config.llms} health={health} value={settings.llm}
                             onChange={(llm) => setSettings({ ...settings, llm })} />
                <span>
                  {!right && (
                    <button className="icon" aria-label="Show sources" title="Show sources" onClick={() => setRight(true)}><RightPanel /></button>
                  )}
                </span>
              </div>
            )}
            entries={entries} selectedId={selectedId} marked={marked} pending={pending} problem={problem}
            maxChars={config.limits.question_max_chars}
            onAsk={(q) => send(q, toRequest(q, settings, config))}
            onRetry={(e) => send(e.question, toRequest(e.question, settings, config))}
            onSelect={showEvidence} onCite={showSource} />
      {(left || right) && <button className="backdrop" aria-label="Close the panel" onClick={() => { setLeft(false); setRight(false) }} />}
      <section className="evidence" ref={evidence} aria-label="Evidence" hidden={!right}>
        <div className="tabs">
          <button aria-pressed={tab === 'sources'} onClick={() => { setTab('sources'); setMarked(null) }}>
            Sources{response ? ` (${response.passages.length})` : ''}
          </button>
          <button aria-pressed={tab === 'diagnostics'} onClick={() => { setTab('diagnostics'); setMarked(null) }}>Diagnostics</button>
          <button className="icon" aria-label="Hide sources" title="Hide sources" onClick={() => setRight(false)}><Close /></button>
        </div>
        {response && entries.length > 1 && <p className="evidence-for">For: {selected.question}</p>}
        {!response && (
          <p className="hint">
            {selected?.status === 'pending' ? 'The sources appear here with the answer.'
              : selected?.status === 'error' ? 'There are no sources, because this question was not answered.'
                : tab === 'sources' ? 'The passages behind each answer appear here, with their scores.'
                  : 'Search times and index quality appear here after a question.'}
          </p>
        )}
        {response && tab === 'sources' && (
          <Sources key={selected.id} response={response} marked={marked?.entryId === selected.id ? marked : null} />
        )}
        {response && tab === 'diagnostics' && <Diagnostics response={response} cacheAvailable={config.cache_available} />}
      </section>
    </div>
  )
}
