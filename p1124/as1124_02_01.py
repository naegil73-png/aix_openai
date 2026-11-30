import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("open_ai_key")
client = OpenAI(api_key=api_key)

MODEL_NAME = "gpt-5.6-sol"

inst_a = "당신은 고집 세고 퉁명스러운 캐릭터 A입니다. 상대방 말에 짧고 짜증 섞인 말투로 반박하세요."
inst_b = "당신은 예민하고 지지 않으려는 캐릭터 B입니다. 상대방 말에 꼬투리를 잡으며 짜증 섞인 말투로 맞받아치세요."

# 첫 시작 멘트
current_msg = "아 진짜 왜 또 그 얘기 꺼내? 짜증나게."
turns = 10  # 총 주고받을 횟수

print(f"[시작] {current_msg}\n")

for i in range(turns):
    if i % 2 == 0:
        speaker = "AI-A"
        resp = client.responses.create(
            model=MODEL_NAME,
            instructions=inst_a,
            input=current_msg,
        )
    else:
        speaker = "AI-B"
        resp = client.responses.create(
            model=MODEL_NAME,
            instructions=inst_b,
            input=current_msg,
        )

    reply = resp.output_text.strip()
    print(f"{speaker}: {reply}\n")
    current_msg = reply  # 상대방의 답변을 다음 턴의 입력으로 전달