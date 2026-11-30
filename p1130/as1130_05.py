# 실시간으로 데이터....

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI

load_dotenv()

api_key = os.getenv('open_ai_key')
message = input('해외여행지 입력: ').strip()
client = OpenAI(api_key=api_key)

try:
    response = client.responses.create(
        model = 'gpt-5.6-sol',
        instructions=''' 당신은 해외여행 전문가입니다.
        여행지에 해당되는 관광코스와 일정을 알려주세요.
        [여행지],[여행지코스],[여행지설명],[일정]을 제안해주세요.
        '''
    result = response.output_text.strip()
    )
except Exception as error:
    print("에러 발생: ",error)

print(result)