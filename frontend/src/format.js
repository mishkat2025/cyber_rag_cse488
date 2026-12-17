export const ms = (v) => (v >= 1000 ? `${(v / 1000).toFixed(1)} s` : v >= 10 ? `${Math.round(v)} ms` : `${v.toFixed(1)} ms`)

export const INDEX_NAMES = { flat: 'Flat (exact)', ivf: 'IVF-Flat', ivfpq: 'IVF+PQ', hnsw: 'HNSW' }

export const modelName = (id) => id.slice(id.indexOf(':') + 1)

// "[2]", "[2, 4]" and "[2-4]": the same patterns the backend checks
export const CITATION = /\[(\d+(?:\s*[,\u2013-]\s*\d+)*)\]/g

export function citedNumbers(group) {
  return group.split(/\s*,\s*/).flatMap((part) => {
    const [from, to] = part.split(/\s*[\u2013-]\s*/).map(Number)
    if (to === undefined) return [from]
    return to >= from && to - from < 100 ? Array.from({ length: to - from + 1 }, (_, i) => from + i) : [from, to]
  })
}
