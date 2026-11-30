# 프로젝트 기획에 따른 단계별 추진을 해주는 프로그램을 구현하시오.
# [데이터분석 프로젝트 제목],[아이디어 기획의도],[4p분석],[실행방안]으로 구성

import os
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI

load_dotenv()

api_key = os.getenv('open_ai_key')

while True:
    message = input('프로젝트 제목을 입력하세요.')

    client = OpenAI(api_key=api_key)
    try:
        response = client.responses.create(
        model = 'gpt-5.6',
        instructions= '프로젝트 기획에 따른 단계별 추진을 해주는 프로그램을 구현하되, [데이터분석 프로젝트 제목],[아이디어 기획의도],[4p분석],[실행방안]으로 구성해 주세요',
        input = message
        )
    except Exception as e:
        print('에러:', e)

    result = response.output_text.strip()
    print(result)