import { modelName } from '../format.js'

const PROVIDERS = { gemini: 'Google', groq: 'Groq', openrouter: 'OpenRouter' }

/** The model menu at the top of the chat, with a note when the choice matters. */
export default function ModelPicker({ llms, health, value, onChange }) {
  const model = llms.find((m) => m.id === value)
  const state = health?.llms.find((m) => m.id === value)
  const note = state?.problem
    ?? (!model.local ? `Your question and the passages are sent to ${PROVIDERS[model.provider] ?? model.provider}.`
      : state && !state.loaded ? 'Not in memory yet. The first answer takes a little longer.' : null)
  return (
    <div className="model">
      <label htmlFor="llm" className="hidden">Model</label>
      <select id="llm" value={value} onChange={(e) => onChange(e.target.value)}>
        {[true, false].filter((local) => llms.some((m) => m.local === local)).map((local) => (
          <optgroup key={String(local)} label={local ? 'On this computer' : 'Online'}>
            {llms.filter((m) => m.local === local).map((m) => <option key={m.id} value={m.id}>{modelName(m.id)}</option>)}
          </optgroup>
        ))}
      </select>
      {note && <p className={`note ${state?.problem ? 'warn' : ''}`}>{note}</p>}
    </div>
  )
}
