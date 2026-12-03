# gtp에세 재료를 알려주고, 그에 합당한 레시피를 알려달라고 요청하시오.
# 레시피를 받은 후 재료를 추가해서 그를 반영한 레시피를 요청하시오

import os
import time
from dotenv import load_dotenv
from pathlib import Path
import openai
from openai import OpenAI

here = Path(__file__).resolve()
for i, p in enumerate(here.parents,start=1):
    print(f"{i}번째: {p}")

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR/'.env'
load_dotenv(ENV_FILE)

api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)

ASSISTANT_INSTRUCTIONS = '''
당신은 요리 전문가입니다. 입력하는 재료에 맞는 레시피를 3개만 알려주세요.
단계별로 알려주되, 요리제목, 재료, 조리시간, 조리방법 등을 알려주세요
'''

def create_turn(user_input,previous_id:str|None):
    request_options : dict = {
        'model':'gpt-5.6-sol',
        'instructions':'ASSISTANT_INSTRUCTIONS',
        'input': 'ingredient',
        'max_output_token':600,
    }
    if previous_id is not None:
        request_options['previous_response_id'] = previous_id # previous_response_id는 ai가 이전응답을 알아보는 id이름임. previous_id는 이전응답의 value임
    try:
        response = client.responses.create(**request_options,stream=True) # 딕셔너리의 값만 꺼내 줌
    except Exception as e:
        print(f"에러코드: {e}")

    return response

ingredients = input('재료입력: ')

# 실행시간을 재려면
start_at = time.perf_counter()
first_delta_at = None

# 실행한 결과를 파일로 만드려면,
pieces = []
completed_response = None

first_response = create_turn(ingredients, previous_id=None)

