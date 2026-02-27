pip list : 설치 패키지 리스트

-docker postgrepsql, pgvector
docker run -d \
  --name pgvector14 \
  -p 5433:5432 \
  -e POSTGRES_PASSWORD=postgres \
  pgvector/pgvector:pg14


langchain 패키지(조립형 프레임 워크)
pip install \
  langchain \
  transformers \
  sentence-transformers

transformers : huggingface llm
sentence-transformers : embedding model

langchain huggingface interface api
pip install langchain-huggingface
pip install huggingface_hub

fastAPI 패키지
pip install \
  fastapi \
  uvicorn

postgresql 패키지
pip install \
  psycopg2-binary \
  sqlalchemy

psycopg2-binary : postgresql 연동
sqlalchemy : ORM, DB 연결

환경변수 조회 패키지
pip install python-dotenv

fastAPI
  1. python -m venv venv: 가상환경
  1-1. source venv/Scripts/activate: 가상환경 활성화 <=> deactivate: 바활성화
  2. pip install fastapi uvicorn: 필수 패키지 설차
  3. uvicorn app.main:app --reload: 서버 실행
  app.main => 폴더명.파일명
  :app => fastAPI 객체명

파이썬 패키지 모드
  1. __init__.py 폴더를 하나의 패키지로 인식하기 위해선 
     python -m 패키지.모듈 로 실행해줘야함

프로젝트 의존성 패키지 목록 관리 파일 생성 => 최신화 하려면 다시 실행하면됨
pip freeze > requirements.txt

포에트리 사용시 requirements 생성
poetry export -f requirements.txt --output requirements.txt

git clone 시
pip install -r requirements.txt로 모듈 한번에 설치

huggingface llm 두가지 사용법
1. HuggingFace Hub에 배포된 모델로 Inference 하는 방법 (해당 방법의 경우 API를 사용하는 것)
2. HuggingFace Hub에 모델을 Local에서 Inference 하는 방법 (로컬 머신에 충분한 GPU가 존재해야함)



