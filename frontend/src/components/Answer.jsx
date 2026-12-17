import { createContext, useContext } from 'react'
import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { CITATION, citedNumbers } from '../format.js'

/** Turns "[2][4]" in the answer's text (not in code) into <cite> elements. */
function remarkCitations() {
  // Without this, a line such as "[1]: https://…" would vanish and turn every [1] into an outside link
  const data = this.data()
  data.micromarkExtensions = [...(data.micromarkExtensions ?? []), { disable: { null: ['definition'] } }]

  const walk = (node) => {
    if (!node.children) return
    node.children = node.children.flatMap((child) => {
      if (child.type !== 'text') {
        walk(child)
        return [child]
      }
      return child.value.split(CITATION).flatMap((piece, i) => {      // odd pieces are the numbers in brackets
        if (i % 2 === 0) return piece ? [{ type: 'text', value: piece }] : []
        return citedNumbers(piece).map((n) => ({
          type: 'citation',
          data: { hName: 'cite', hProperties: { n: String(n) } },
          children: [{ type: 'text', value: `[${n}]` }],
        }))
      })
    })
  }
  return walk
}

const Evidence = createContext(null)               // { passages, marked, onCite } for the citation buttons

const PLUGINS = [remarkGfm, remarkCitations]

// Models sometimes answer in full and add the refusal sentence for one missing detail. That is not a refusal.
const OPENS_WITH_REFUSAL = /^\W*the (retrieved )?(sources|passages) do not contain/i

function notices(r) {
  const out = []
  if (r.refused_loose && (OPENS_WITH_REFUSAL.test(r.answer) || !r.citations.length)) {
    out.push(['info', 'Not enough information in the sources',
      'The answer says what the sources do cover. Try other words, more sources, or fewer filters.'])
  } else if (r.refused_loose) {
    out.push(['info', 'Only partly answered', 'The sources do not cover everything in this question.'])
  }
  if (r.unsupported) out.push(['warn', 'Unsupported answer', 'It cites none of the sources, so do not rely on it.'])
  if (r.invalid_citations.length) {
    out.push(['warn', 'Wrong citation',
      `The answer cites ${r.invalid_citations.map((n) => `[${n}]`).join(', ')}, which is not among its sources.`])
  }
  if (r.cut_off) out.push(['warn', 'Answer cut off', 'It reached the length limit. Ask a narrower question.'])
  return out
}

function Citation({ n }) {
  const { passages, marked, onCite } = useContext(Evidence)
  const source = passages[Number(n) - 1]
  if (!source) return <span className="cite wrong" title="This source does not exist">{n}</span>
  return (
    <button className="cite" data-source={source.source} aria-pressed={marked === source.n}
            aria-label={`Show source ${n}: ${source.title}`} title={source.title}
            onClick={() => onCite(source.n)}>{n}</button>
  )
}

const COMPONENTS = {
  cite: Citation,
  a: ({ href, children }) => <a href={href} target="_blank" rel="noreferrer">{children}</a>,
  table: ({ children }) => <div className="table"><table>{children}</table></div>,
}

export default function Answer({ response, marked, onCite }) {
  return (
    <Evidence value={{ passages: response.passages, marked, onCite }}>
      {notices(response).map(([kind, title, text]) => (
        <p key={title} className={`notice ${kind}`}><strong>{title}</strong> {text}</p>
      ))}
      <div className="answer">
        <Markdown remarkPlugins={PLUGINS} components={COMPONENTS} disallowedElements={['img']}>{response.answer}</Markdown>
      </div>
    </Evidence>
  )
}
