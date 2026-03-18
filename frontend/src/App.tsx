// 메인 화면 컴포넌트임
// 앞으로 실제로 보게 될 화면 UI를 구성하고, 버튼, 입력창, 결과창과 같은 것들을 여기에서 시작함

import { useState } from 'react'
import './App.css'

function App() { // 이 함수 안에서 우리의 UI를 만들게 될 것임
  const [question, setQuestion] = useState('') // 입력창 안에 있는 문자열을 React가 관리하도록 만드는 것임
  // question : 현재 입력창 값 , setQuestion(...) : 입력값을 바꾸는 함수
  // 사용자가 타이핑하면 그 값을 계속 question에 저장하게 됨

  const handleAsk = async () => {
    if(question.trim() === '') {
      console.log('빈 질문은 보낼 수 없음')
      return
    }
    try {
      const response = await fetch('http://127.0.0.1:8000/ask', { // 네트워크 요청은 시간이 걸리므로 비동기로 처리해야 함
        method : 'POST', // POST 방식으로
        headers : {
          'Content-Type' : 'application/json', // JSON 보낸다고 선언
        },
        body : JSON.stringify({ // 자바스크립트 객체를 JSON 문자열로 바꿔서 전송
          question: question, // 서버로 실제로 가는 데이터의 형태 : (question : 흑슬리 사거리 알려줘)
        }),
      })
      const data = await response.json() // 서버 응답 본문을 JSON으로 읽는 단계
      console.log('서버 응답 : ', data)
    } catch(error) {
      console.error('요청 실패 : ', error) // 요청 실패 시 처리
    }
    
  }
  return (
    <div className="app-container">
      <h1>BattleCats LLM</h1>
      <div className ="input-area">
        <input
        type = "text"
        placeholder = "질문을 입력하세요"
        value = {question} // 입력창의 현재 내용을 state 값과 연결하는 것임
        onChange = {(e) => setQuestion(e.target.value)} // 사용자가 입력창의 내용을 바꿀 때마다 실행됨
        />
        <button onClick={handleAsk}>질문 보내기</button> 
      </div>
    </div>
  )
}

export default App // App 컴포넌트를 다른 파일에서 가져다 쓸 수 있게 내보내는 코드임
