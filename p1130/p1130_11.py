# 멀티턴 : 요리재료를 2개 이상 입력해서 레시피를 받고, 추가 및 변경할 재료를 입력하는 코드

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI

# 1. 파일불러오기
load_dotenv()
api_key = os.getenv('open_ai_key')

# 2. input()
ingredients = input('냉장고 속에 있는 재료를 입력하세요. 쉼표로 구분 >>')

# 3. client생성
client = OpenAI(api_key=api_key)

# 4. 모델생성
started_at = time.perf_counter()
first_delta_at = None
pieces:list[str] = []
completed_response = None

# 이전데이터가 있는지 확인해서 있으면 이전데이터를 가지고 리턴
ASSISTANT_INSTRUCTIONS = (
'''당신은 요리 전문가입니다. 재료를 보고 요리제목,요리순서,대체재료 등을 알려주세요'''
)

# create 함수 생성 - int,float,str,bool
def create_turn(user_input:str,previous_id:str|None):
    request_options:dict[str,object] = {
        'model':'gpt-5.6',
        'instructions':ASSISTANT_INSTRUCTIONS,
        'input':user_input,
        'max_output_tokens':600
    }
    # 이전데이터가 있으면
    if previous_id is not None:
        request_options['previous_response_id'] = previous_id

    response = None

    # 모델생성후 요청
    try:
        response = client.responses.create(**request_options)
    except Exception as e:
        print('에러코드 : ',e)
        raise

    if response is None or not(response.output_text or '').strip():
        raise RuntimeError('응답이 없습니다.')

    return response

if ingredients:
    try:
        while True:
            response = create_turn(ingredients, completed_response.id \
                                   if completed_response is not None else None,)
            completed_response = response
            print()
            print(response.output_text.strip())

            ingredients = input('추가 및 변경 재료를 입력하세요:  (종료 : q)')
            if not ingredients or ingredients.lower() == 'q':
                break

    except Exception as e:
        print('오류 발생',e)
else: print('재료를 입력해 주세요.')