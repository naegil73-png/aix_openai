# 여행 검색
# 여행지를 입력하면
# 여행제목, 여행기간, 교통편,일정, 이동시간, 식사장소, 여행장소
# pyddantic json형태로 리턴받아 출력하시오.
# 모더레이션도 포함해서 구현하시오.

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI
from pydantic import BaseModel, Field

class tourPlan(BaseModel):
    title : str = Field(description="여행 이름")
    place : str = Field(description="여행지")
    period : str = Field(description="여행 기간")
    transfer : str = Field(description="교통편")
    meal : str = Field(description="식사")
    course : list[str] = Field(
        min_length=4,
        max_length=6,
        description="순서대로 방문할 장소"
        )
    tour_note: str = Field(description='여행지 정보안내')

class accommo(BaseModel):
    title: str = Field(description='숙소 안내')

    name : list[str] = Field(description='숙소이름')
    address : list[str] = Field(description='숙소 주소')
    price : int = Field(description='숙소 가격')
    accomm_note: str = Field(description='숙소 참고사항')

load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)



def is_flagged(text:str) -> bool:
    try:
        moderation = client.moderations.create (
            model = 'omni-moderation-latest'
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
        '여행지와 일정을 입력하세요(예: 경주, 2박3일)'
    )
    print('첫번째 입력내용 안전검사: 통과')

except Exception as e:
    print(f'에러코드: {e}')



CACHE_POLICY_LINE = (
    '여행지로 여행을 가려고 합니다. 서울에서 차량을 렌트해서 가며, 입력내용을 반영해서 여행일정과 식사 장소, 숙소를 제시해 주세요.' \
    '휴양을 위해 가는 것이므로 너무 타이트하지 않게 잡아 주세요. '
)

CACHE_REFERENCE = '\n'.join(
    f'공통설계기준 : {index:02d}:{CACHE_POLICY_LINE}' for index in range(1,26))

DEVELOPER_GUIDE = f'''
    당신은 여행 전문 가이드입니다.
    tourPlan과 accommo를 반드시 따르고, 당일 일정과 식사, 다음날 일정에 무리가 없도록 짜주시기 바랍니다.
    숙박비는 7~10만원 사이로 하고, 식사 등 편의시설과 너무 동떨어지지 않아야 합니다. 렌트차량을 이용하니
    무료 주차할 수 있는 곳으로 제시합니다.
    [ 공통 수업 설계 참고자료 ]
    {CACHE_REFERENCE}
'''.strip()

CACHE_KEY = 'tour_plan_v1' 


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



def create_tour_plan(user_request:str):
    ''' 요청을 구조화 수업안으로 생성 '''
    try:
        response = client.responses.parse(
            model = 'gpt-5.6-sol',
            input = build_cashed_input(user_request),
            text_format = tourPlan,
            max_output_tokens=1200,
            prompt_cache_key=CACHE_KEY
        )
    except:
        raise RuntimeError('구조화된 여행일정을 만들지 못했습니다.')

    plan = response.output_parsed
    if plan is None:
        raise RuntimeError('구조화된 여행일정을 만들지 못했습니다.')
    return response.plan



def print_tourplan(label:str,plan:tourPlan) -> None:
    print()
    print(f'{label}')
    print(f'여행이름: {plan.title}')
    print(f'여행장소: {plan.place}')
    print(f'여행기간: {plan.period}')

    for index,p in enumerate(plan.p,start=1):
        print()
        print(f'일정.{index}:{p.course}')

    for step_number,step in enumerate(p.steps, start=1):
        print()
        print(f"진행.{step_number}:{step}")

    print(f"여행 참고사항 : {p.tour_note}")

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
    first_response,first_plan = create_tour_plan(first_request)

except Exception as e:
    print('에러코드',e)

print_tourplan('첫번째 여행안',first_plan)
first_cached_tokens, first_cashe_write_tokens = get_cashe_metrics(first_response)

print()
print('[첫번째 요청 캐시 사용량]')
print(f'캐시 읽기 토크:{first_cached_tokens}')
print(f'캐시 쓰기 토크:{first_cashe_write_tokens}')