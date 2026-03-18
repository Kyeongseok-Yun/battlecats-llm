# uvicorn app.main:app --reload : app/main.py 안에 있는 FastAPI 서버(app)를 실행하라
# app.main : app -> 폴더.파일 : 변수 구조임 -> app 폴더의 main.py 파일 안에 있는 app 객체를 실행하라

from fastapi import FastAPI # fastapi 라이브러리 안에 있는 FastAPI 라는 것을 가지고 오겠다, 서버 프레임워크
from fastapi.middleware.cors import CORSMiddleware # CORS 허용
from pydantic import BaseModel # pydantic 라이브러리 안에 있는 BaseModel 이라는 것을 가지고 오겠다, 요청/응답 데이터 검증
from dotenv import load_dotenv
from sqlalchemy import create_engine, text # SQLAlchemy 에서 DB 연결을 만들 때 사용하는 함수, SQL문 실행을 위한 text 함수 import
import os # 환경 변수에 저장된 값을 읽기 위해 os 사용
import logging # 로그 출력을 위한 Python 기본 라이브러리

logging.basicConfig(level=logging.INFO) # INFO 레벨 이상의 로그를 출력하도록 설정
logger = logging.getLogger(__name__) # 현재 파일(main.py)용 로거 객체 생성

load_dotenv() # .env파일 로드, 내용 읽기
api_key = os.getenv("OPENAI_API_KEY") # 파이썬에서 꺼냄
print("API KEY : ", api_key)

database_url = os.getenv("DATABASE_URL") # .env 파일에 있는 DATABASE_URL 값을 가져옴
print("DB URL:", database_url)
engine = create_engine(database_url) # SQLAlchemy 엔진 생성 => 실제 DB 연결을 관리하는 객체 생성

try: # 실제 DB와 연결 시도
    with engine.connect() as connection: #실제 DB에 접속하는 순간
        result = connection.execute(text("SELECT 1")) # 간단한 쿼리 실행, text는 문자열 SQL을 SQLAlchemy에서 안전하게 실행하기 위한 래퍼
        print("DB 연결 성공 : ", result.scalar()) # 결과값 출력

except Exception as e: # 예외 발생 시 처리
    print("DB 연결 실패 : ",e)

app = FastAPI() # FastAPI 객체를 하나 생성하여, app이라는 변수 안에 저장한다. FastAPI의 서버 본체이다. 여기서 app은 어떤 요청을 받고 응답할지 관리하는 객체가 됨

origins = [
    "http://localhost:5173", # 허용할 프론트엔드 주소 목록임
]
app.add_middleware( # FastAPI에 CORS 미들웨어 추가
    CORSMiddleware,
    allow_origins=origins, # 어떤 출처(origin)에서 오는 요청을 허용할지 설정, 여기 있는 주소에서만 API 요청 가능
    allow_credentials=True, # 쿠키, Authorazation 헤더 등 인증 정보를 포함한 요청 허용 여부, 로그인/세션 처리할 때 필요함
    allow_methods=["*"], # 허용할 HTTP 메서드, GET,POST 이렇게 제한할수도 있으나 지금은 개발 단계니까 전체 허용
    allow_headers=["*"], # 허용할 HTTP 헤더, 이것도 지금은 전체 허용 (필요 시 Content-Type, Authorization 등으로 제한 가능)
)
# CORS 존재 이유는, 보안 때문임 (브라우저 레벨에서 거는 필터라고 생각하면 편함)
# 현재 프론트 : http://localhost:5173, 백엔드 : http://127.0.0.1:8000
# 서로 다른 origin이기 때문에, 프론트에서 요청을 보내더라도 백엔드 쪽에서 허용되지 않은 주소라면 요청을 차단해버림

class AskRequest(BaseModel) : # 이 API는 이 구조의 JSON만 받겠다 + 자동으로 검증하고 객체로 변환해라
    # BaseModel 사용 시엔, Pydantic이 이 클래스를 "특수한 데이터 모델"로 만들어 줌. 타입 검사, 필드 누락 검사 등 추가적인 검증 실시
    question: str # 사용자가 입력한 질문 (문자열)

@app.get("/") # 데코레이터라고 불리는 문법이다. 사용자가 / 주소로 GET 요청을 보내면 아래 함수를 실행하라 라는 뜻임
def read_root(): # read_root 라는 함수를 정의한 것임. "루트 주소를 조회하라" 라는 의미로 이름 붙임
    return {"message": "backend is running"} # 함수가 실행되면, 이 데이터를 반환하라는 명령어임


@app.get("/health") # health 주소에 대한 GET 요청 처리
def health_check(): # health 요청을 처리할 함수 (상태 체크용 함수)
    return {"status": "ok"} # 서버 상태 점검 요청이 오면 이것을 반환하라는 명령어임


@app.post("/ask") # ask 주소에 대한 POST 요청 처리
def ask(request: AskRequest): # request는 AskRequest 형태로 자동 변환된 객체
    logger.info(f"Received question : {request.question} ") # 들어온 질문을 로그로 출력
    return {"received_question": request.question} # 받은 질문을 그대로 응답으로 반환, request.question은 JSON의 question 값을 꺼내는 방식