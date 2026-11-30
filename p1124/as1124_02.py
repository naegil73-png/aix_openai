import os
from dotenv import load_dotenv
import openai
from openai import OpenAI

load_dotenv()
api_key = os.getenv('open_ai_key')

message = '인사해 주세요'
client = OpenAI(api_key=api_key)
try:
    response = client.responses.create(
        model = 'gpt-5.6-sol',
        instructions='상냥하게 응해 주세요',
        input = message
    )
except Exception as error:
    print('에러 발생:',error)

result = response.output_text.strip()

if not result:
    raise RuntimeError('표시할 텍스트가 없습니다.')

print(result)