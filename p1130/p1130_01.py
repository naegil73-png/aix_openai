import os
from dotenv import load_dotenv
from openai import OpenAI
import openai
from pathlib import Path # 만약, 폴더 경로가 다를 경우, 필요

BASE_DIR = Path(__file__).resolve().parent.parent # 현재 파일의 위치 알려줌
ENV_FIEL = BASE_DIR / '.env' # 
load_dotenv(ENV_FIEL) # 윗줄없이 load_dotenv(BASE_DIR/'.env')로 해도 됨

# load_dotenv() # 파일과 env파일이 같은 폴더에 있을 때는 이렇게 씀

api_key = os.getenv('open_ai_key')
ora_conn = os.getenv('ora_conn')
print('api키 읽기',os.getenv('open_ai_key'))
print('conn',ora_conn)

# open ai 클라이언트 생성 : api연결을 시켜주는 역할
client = OpenAI(api_key = api_key)

# open ai에 보낼 검색어 입력
message = input('오늘의 주식시세에서 알고 싶은 종목 입력:')
print('입력검색 :', message)

# 모델에 메시지 요청
try:
    response = client.responses.create(
        # 입력사항 : model: 사용할 모델지정, instruction : 지시사항(역할부여, 문서정의, 설명내용), input(요청내용, 검색어)
        model = 'gpt-5.6',
        instructions='주식전문가입니다. 해당 주식종목에 대해 분석해 주세요. [오늘예측],[앞으로 전망]',
        input = message,
        max_output_token = 1000 #(출력 범위 1천으로 제한)
    )

except openai.APIError as error:
    print('error: ',error) 
except Exception as e: # 에러 하나로 해결
    print('error:',e)

# 검색 출력
result = response.output_text.strip()
print('검색결과:')
print(result)
print(f'응답식별자:', response.id)
print(response)