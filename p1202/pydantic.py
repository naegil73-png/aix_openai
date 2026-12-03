# [과제]
# 요리재료 이미지를 입력하면, 
# 요리 2개 이상 추천, 
# [요리추천] /[요리제목],[요리재료],[요리시간],[요리순서] 로 출력하되
# 파인다이닝 형태, 모더레이션 활용해서 제출

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI
from pydantic import BaseModel, Field

class cookPlan(BaseModel):                                 # 각 요소에 적용될 방향, 목적
    title : str = Field(description="요리방향")             # 파인다이닝은 변수명:자료형태 = Field(description="변수명"), 문자열은 str, 리스트[문자]이면 list[str]
    ingredient : str = Field(description="요리재료")        # 
    period : str = Field(description="요리시간")
    sequences : list[str] = Field(description="요리순서")
    course : list[str] = Field(
        length=2,
        description="추천할 요리 2개 이상"
        )
    cook_note: str = Field(description='요리안내')

class cookActivity(BaseModel):                              # 각 요리에 공통적으로 적용할 목차
    title : str = Field(description="요리 제목")             # 파인다이닝은 변수명:자료형태 = Field(description="변수명"), 문자열은 str, 리스트[문자]이면 list[str]
    ingredient : str = Field(description="요리재료")
    period : str = Field(description="요리시간")
    sequences : list[str] = Field(description="요리순서")
    cookPlan : list[str] = Field(
        length=2,
        description="추천할 요리 2개 이상"
        )
    cook_note: str = Field(description='요리안내')


load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)



def is_flagged(text:str) -> bool:
    try:
        moderation = client.moderations.create (
            model = 'omni-moderation-latest',
            input=text
        )
    except Exception as e:
        print("에러 발생: ",e)
        raise RuntimeError('모더레이션 체크 실패')
    return moderation.results[0].flagged



def read_safe_request(prompt:str) -> str:
    user_request = input(prompt).strip()
    if not user_request:
        raise ValueError('입력값이 없습니다. 다시 입력해 주세요.')

    if is_flagged(user_request):
        print("입력한 값이 위험한 내용입니다. 다시 입력해 주세요.")
        raise SystemExit(0)
    return user_request



try:
    first_request = read_safe_request(
        '재료를 2개 이상 입력하세요(예: 양파, 당근)'
    )
    print('첫번째 입력내용 안전검사: 통과')

except Exception as e:
    print(f'에러코드: {e}')



CACHE_POLICY_LINE = (
    "사용자가 가지고 있는 식재료만을 활용해서 평상시 식사로 부담 없이 만들 수 있으면서도 평소보다 조금 더 특별하게 즐길 수 있는 한 끼 메뉴를 2개 정도 제안해 주세요. "
    "새로운 장보기는 권하지 않고 보유 재료 내에서 대체법을 안내하며, "
    "30분 내외로 완성할 수 있는 간단한 조리법과 접시에 깔끔하게 담아내는 플레이팅 팁 한 가지를 함께 알려줍니다."
)

CACHE_REFERENCE = '\n'.join(
    f'공통설계기준 : {index:02d}:{CACHE_POLICY_LINE}' for index in range(1,26))

DEVELOPER_GUIDE = f'''
    당신은 평상시 집밥을 조금 더 근사하게 만들어주는 데일리 셰프입니다. 
    거창한 파티나 코스 요리가 아니라, 사용자가 지금 가진 식재료만으로 평소 식사보다 한 끗 더 신경 쓴 기분 좋은 한 끼를 제안해 주세요.
    {CACHE_REFERENCE}
'''.strip()

CACHE_KEY = 'cook_plan_v1' 


def build_cashed_input(user_request:str) -> list[dict[str,object]]:
    '''고정 cash정보를 접두사로 붙여서 사용자 input과 함께 전달'''
    return [
        {
            'type':'message',
            'role':'developer',
            'content':[
                {
                    'type':'input_text',
                    'text':DEVELOPER_GUIDE,
                    'prompt_cache_breakpoint':{'mode':'explicit'}
                }
            ]
        },
        {
            'type':'message',
            'role':'user',
            'content':[
                {
                    'type':'input_text',
                    'text':user_request
                }
            ]
        }
    ]



def create_cook_plan(user_request:str):
    ''' 요청을 구조화 수업안으로 생성 '''
    try:
        response = client.responses.parse(
            model = 'gpt-5.6-sol',
            input = build_cashed_input(user_request),
            text_format = cookPlan,
            max_output_tokens=1200,
            prompt_cache_key=CACHE_KEY
        )
    except:
        raise RuntimeError('구조화된 요리레시피를 만들지 못했습니다.')

    plan = response.output_parsed
    if plan is None:
        raise RuntimeError('구조화된 요리레시피 만들지 못했습니다.')
    return response, plan



def print_cookplan(label:str,plan:cookPlan) -> None:
    print()
    print(f'{label}')
    print(f'요리제목: {plan.title}')
    print(f'요리재료: {plan.ingredient}')
    print(f'요리시간: {plan.period}')

    for index,c in enumerate(plan.course,start=1):
        print()
        print(f'추천요리.{index}:{c}')

    for step_number,step in enumerate(plan.sequences, start=1):
        print()
        print(f"요리순서.{step_number}:{step}")

    print(f"요리안내 : {plan.cook_note}")

print()

def get_cashe_metrics(response) -> tuple[int,int]:
    '''응답에서 캐시 읽기와 쓰기 토큰'''
    input_details = getattr(response.usage, 'input_token_details',None)
    if input_details is None:
        return 0,0
    cached_tokens = getattr(input_details,'cached_tokens',0) or 0
    cache_write_tokens = getattr(input_details,'cache_write_tokens',0) or 0
    return cached_tokens, cache_write_tokens



try:
    first_response,first_plan = create_cook_plan(first_request)

except Exception as e:
    print('에러코드',e)

print_cookplan('첫번째 레시피',first_plan)
first_cached_tokens, first_cashe_write_tokens = get_cashe_metrics(first_response)

print()
print('[첫번째 요청 캐시 사용량]')
print(f'캐시 읽기 토크:{first_cached_tokens}')
print(f'캐시 쓰기 토크:{first_cashe_write_tokens}')