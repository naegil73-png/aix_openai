# 냉장고 재료를 입력받아 GPT에게 요리법 10개 추천받기

from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os


# -----------------------------------------
# 1. .env 파일 위치 설정
# -----------------------------------------

# 현재 파이썬 파일이 있는 폴더
current_folder = Path(__file__).resolve().parent

# 한 폴더 위의 .env
env_path = current_folder.parent / ".env"

load_dotenv(env_path)


# -----------------------------------------
# 2. API 키 가져오기
# -----------------------------------------

api_key = os.getenv("open_ai_key")

if not api_key:
    raise ValueError(
        f"API 키를 찾을 수 없습니다.\n"
        f".env 위치: {env_path}"
    )


# -----------------------------------------
# 3. OpenAI 클라이언트
# -----------------------------------------

client = OpenAI(api_key=api_key)


# -----------------------------------------
# 4. 냉장고 재료 입력
# -----------------------------------------

print("=" * 60)
print("냉장고에 있는 재료를 입력하세요.")
print("재료는 2개 이상 입력해야 합니다.")
print("예: 계란, 양파, 대파")
print("=" * 60)

while True:

    ingredients = input("재료 입력 : ")

    # 쉼표를 기준으로 재료 분리
    ingredient_list = [
        ingredient.strip()
        for ingredient in ingredients.split(",")
        if ingredient.strip()
    ]

    # 2개 이상인지 확인
    if len(ingredient_list) >= 2:
        break

    print()
    print("※ 재료를 2개 이상 입력하셔야 합니다.")
    print("예: 계란, 양파")
    print()


# -----------------------------------------
# 5. GPT에게 요리 추천 요청
# -----------------------------------------

ingredient_text = ", ".join(ingredient_list)

prompt = f"""
냉장고에 다음과 같은 재료가 있습니다.

{ingredient_text}

이 재료들을 활용해서 만들 수 있는 요리 10가지를 추천해주세요.

조건:

1. 입력한 재료를 반드시 주요 재료로 활용하세요.
2. 부족한 재료는 일반적인 양념이나 추가 재료를 사용해도 됩니다.
3. 실제로 집에서 만들 수 있는 요리를 추천하세요.
4. 서로 너무 비슷한 요리만 반복하지 마세요.
5. 각 요리마다 다음 내용을 알려주세요.

요리 이름:
필요한 재료:
조리 방법:
예상 조리 시간:

10가지 요리를 추천해주세요.

마지막에는 입력한 재료를 가장 효율적으로 활용할 수 있는
추천 요리 1개를 선정하고 그 이유도 설명해주세요.
"""


# -----------------------------------------
# 6. GPT API 호출
# -----------------------------------------

print()
print("=" * 60)
print("ChatGPT가 요리법을 추천하고 있습니다...")
print("=" * 60)
print()


response = client.responses.create(
    model="gpt-6.2-astra",
    input=prompt
)


# -----------------------------------------
# 7. 결과 출력
# -----------------------------------------

print("=" * 60)
print("냉장고 재료")
print("=" * 60)

print(ingredient_text)

print()
print("=" * 60)
print("추천 요리 10가지")
print("=" * 60)
print()

print(response.output_text)