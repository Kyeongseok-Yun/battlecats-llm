// React 앱의 시작점임
// React 앱을 브라우저에 연결하는 파일이라고 보면 됨

import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
