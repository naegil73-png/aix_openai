# gpt를 여행설계 전문가로 설정하고, 3박 4일 여행코스를 짜달라고 할 것, 출발은 서울, 기차여행
# 코스에는 여행일정과 식사, 숙소도 제시할 것
# 환경변수는 db2에 있는 것 사용할 것

import os
from dotenv import load_dotenv
from pathlib import Path
import openai
from openai import OpenAI

here = Path(__file__).resolve()
for i, p in enumerate(here.parents, start=1):
    print(f"{i}번째:",p)

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR/'db2'/'.env'
load_dotenv(ENV_FILE)

api_key = os.getenv('open_ai_key')

message = input("여행장소를 입력하세요:")
client = OpenAI(api_key=api_key)

try: 
    response = client.responses.create(
        model = 'gpt-5.6-sol',
        instructions='''여행장소를 받아서 3박 4일 기차여행 일정을 짜주세요. 
                      여행에서 관광명소는 기본이고 식당과 숙소도 같이 소개해 주세요. ''',
        input = message
    )
    
    result = response.output_text

except Exception as error:
    print("에러 발생:",error)

print('-'*50)
print(result)
print('-'*50)