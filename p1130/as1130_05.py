# GPT에게 2박3일 여행지에 해당되는 관광코스와 일정을 
# [여행지],[여행지코스],[여행지설명],[일정]으로 나누어 제안 받는 코드 작성하고, 그 결과를 파일로 저장


import os
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("open_ai_key")

message = input("여행장소를 입력해 주세요: ")
started_at = time.perf_counter()
client = OpenAI(api_key=api_key)

first_delta_at = None
pieces = []
completed_response = None

try:
    response = client.responses.create(
        model="gpt-5.6-sol",
        instructions="""2박3일 여행지에 해당되는 관광코스와 일정을 알려주세요.
        [여행지],[여행지코스],[여행지설명],[일정]을 제안""",
        input=message,
        stream=True,
    )
    for event in response:
        if event.type == "response.output_text.delta":
            if first_delta_at is None:
                first_delta_at = time.perf_counter()  # 철자 수정

            pieces.append(event.delta)
            print(event.delta, end="", flush=True)
        elif event.type == "response.completed":
            completed_response = event.response

except Exception as error:
    print("에러 발생:", error)

finished_at = time.perf_counter()

if completed_response is None:
    raise RuntimeError("response.completed 이벤트를 받지 못함")

full_text = "".join(pieces)

if not full_text.strip():
    raise RuntimeError("수집한 데이터가 없습니다.")

# 저장할 내용(full_text)을 f.write() 안에 전달
with open("tour.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print()
if first_delta_at is not None:
    print(f"첫번째 출력된 시간 : {first_delta_at - started_at:.2f} 초")
print(f"전체 소요 시간 : {finished_at - started_at:.2f} 초")
print(f"수집한 전체 글자개수 : {len(full_text)} 개")
print(f"완료 이벤트 확인 : {completed_response.status == 'completed'}")