# GPT에게 2박3일 여행지에 해당되는 관광코스와 일정을 
# [여행지],[여행지코스],[여행지설명],[일정]으로 나누어 제안 받는 코드 작성하고, 그 결과를 파일로 저장

import os
import time
from dotenv import load_dotenv
import openai
from openai import OpenAI

load_dotenv()
api_key = os.getenv('open_ai_key')

message = input('여행지를 입력해 주세요.')
client = OpenAI(api_key=api_key)
started_at = time.perf_counter()

first_delta_at = None
pieces = []
completed_response = None

try:
    response = client.responses.create(
        model = 'gpt-5.6-sol',
        instructions='''2박3일 여행지에 해당되는 관광코스와 일정을 [여행지],[여행지코스],[여행지설명],[일정]으로 구성되게 
        제안해 주세요.''',
        input = message,
        stream = True
)
    for event in response:
        if event.type == 'response.output_text.delta': # delta는 새로 추가된 글자 조각이라는 속성을 가짐
            if first_delta_at == None: # 새로 추가된 글자가 없다면, 즉, 첫 글자라면
                first_delta_at = time.perf_counter() # 지금 시간을 할당하라

            pieces.append(event.delta) # pieces에 추가된 글자를 합하라
            print(event.delta) # 추가된 글자들을 출력하라
        elif event.type == 'response.completed': # 파일 저장, DB적재 처럼 중간에 끊긴 파일을 저장하면 안될 경우에는 사용해야 함
            completed_response = event.response # response.completed가 오면, event.response안에 응답종료와 최종요약정보가 담겨서 옴


except Exception as error:
    print()