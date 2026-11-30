# 냉장고안에 들어있는 재료(2개 이상)를 입력해서
# 해당되는 요리를 추천받는 프로그램 구현

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR/'db2'/'.env'
load_dotenv(ENV_FILE)

api_key = os.getenv('open_ai_key')

message = input("냉장고에 있는 재료를 입력하세요: ").strip()
message1 = message.strip(',')
client = OpenAI(api_key=api_key)

started_at = time.perf_counter()

try:
    response = client.responses.create(
        model = 'gpt-5.6-sol',
        instructions='냉장고에 있는 재료를 입력받아 이를 이용한 요리를 3가지 알려주세요.',
        input = message
    )

    result = response.output_text.strip()
except Exception as error:
    print('에러 발생:', error)

finished_at = time.perf_counter()

print('-'*50)
print(result)
print('-'*50)
print('소요시간: ',finished_at-started_at)