# 경제전문가로 가정
# 2027년 주식시세가 어떻게 될 지 알려주는 프로그램을 구현하시오.
# 반도체주, 전력시설주, 우주항공주 각각에 대한 설명, 1000자 이내로 짧게 설명요청

import os
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI

load_dotenv()
api_key = os.getenv('open_ai_key')

message = input('궁금한 사항을 입력하세요: ')
client = OpenAI(api_key=api_key)

try:
    response = client.responses.create(
        model = 'gpt-5.6-sol',
        instructions='당신은 경제전문가입니다. 2027년 주식 시세가 어떻게 될 지 알려주세요.' \
        '유망한 주식 부류를 5가지 골라주고 이유를 알기 쉽게 설명해 주세요',
        input = message
    )
    result = response.output_text.strip()

except Exception as error:
    print('에러 발생',error)

print('-대박기원'*30)
print(result)
print('-대박기원'*30)