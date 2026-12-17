// Every call to the backend. A problem always becomes an ApiError with a message a person can act on.
export class ApiError extends Error {
  constructor(code, message) {
    super(message)
    this.code = code
  }
}

const DOWN = new ApiError('backend_down',
  'The backend does not answer. Start it with run.ps1 (Windows) or run.sh (Mac), wait until it says "Ready", then try again.')

async function call(path, options) {
  let reply, data
  try {
    reply = await fetch(path, options)
    data = await reply.json()
  } catch {
    throw DOWN                       // no connection, or something other than the backend answered
  }
  if (!reply.ok) throw new ApiError(data?.error?.code ?? 'error', data?.error?.message ?? 'The backend reported an unknown problem.')
  return data
}

export const getConfig = () => call('/config')
export const getHealth = () => call('/health')
export const getParent = (id) => call(`/parent/${encodeURIComponent(id)}`)
export const ask = (body) => call('/ask', {
  method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
})
