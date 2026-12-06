# API에 연결되었다는 메시지를 gpt를 통해서 작성하시오

import os
from dotenv import load_dotenv
from pathlib import Path
import openai
from openai import OpenAI

load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)

message = input('입력하세요.')
try:
    response = client.responses.create(
        model = 'gpt-5.6-sol',
        instructions='요청에 간결하게 작성하세요',
        input = message
    )
except Exception as e:
    print('에러 발생: ',e)

result = response.output_text.strip()
if not result:
    raise RuntimeError('api에 응답할 텍스트가 없습니다.')

print(result)

