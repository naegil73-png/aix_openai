# 멀티턴
# 여행지를 입력하면 1박2일 여행코스로 추천: 경주로 여행을 할 거야. 부산에서 출발해서 1박 2일 코스로 추천해줘
# 추가 요청 시 2박 3일 코스로 변경해줘

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI

load_dotenv()
api_key = os.getenv('open_ai_key')

client  = OpenAI(api_key=api_key)
assistant_instructions = '경주에 1박2일로 여행을 할 거야. 부산에서 출발하는 1박 2일 코스로 추천해줘. 식사와 숙소 추천도 해줘'

def create_turn(user_input, previous_id:str | None):
    request_options : dict = {
        'model':'gpt-5.6-sol',
        'instructions': assistant_instructions,
        'input': user_input,
        'max_output_token':600
    }

    if previous_id is not None:
        request_options['previous_response_id'] = previous_id

    try: 
        response = client.responses.create(**request_options,stream=True)

    except Exception as error:
        print("에러 발생: ", error)

    return response

ingredient = input('재료를 입력하세요(예:양파, 당근): ')

started_at = time.perf_counter()
first_delta_at = None
pieces = []

completed_response = None

first_response = create_turn(ingredient, previous_id=None)

print()

for event in first_response:
    if event.type == 'response.output_text.delta':
        if first_delta_at == None:
            first_delta_at = time.perf_counter()

        pieces.append(event.delta)
        print(event.delta, end='',flush=True)

    elif event.type == 'resopnse.completed':
        completed_response = event.response

print()

follow_up = input('추가요청: ')
second_response = create_turn(follow_up,previous_id=completed_response.id)

print()

# 스트리밍 응답 받기
for event in second_response:
    if event.type =='response.output_text.delta':
        pieces.append(event.delta)           # 부분적인정보를 리스트에 저장
        print(event.delta,end='',flush=True) # 바로 출력
    elif event.type == 'response.completed':
        completed_response2 = event.response  # 완료정보를 저장

finished_time = time.perf_counter() # 시간생성-종료시간.
#----------------------------------------------------------------------
# 6. 완료정보 확인
all_txt = ''.join(pieces)
print('전체 글자수 : ',len(all_txt))
print('첫번째 id : ',completed_response.id)
print('두번째 id : ',completed_response2.id)
print('첫번째 응답까지 걸린 시간 : ',first_delta_at-started_time)
print('실행시간 : ',finished_time-started_time)