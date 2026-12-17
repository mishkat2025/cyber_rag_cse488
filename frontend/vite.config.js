import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// `npm run dev` only: the page runs on port 5173 and passes these calls to the backend.
const backend = 'http://127.0.0.1:8000'

export default defineConfig({
  plugins: [react()],
  server: { proxy: { '/ask': backend, '/config': backend, '/health': backend, '/parent': backend } },
})
