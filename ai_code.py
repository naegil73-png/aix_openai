# # 1. 환경변수에 있는 naver_id를 출력

# import os
# from dotenv import load_dotenv

# load_dotenv()
# print('naver아이디: ',os.getenv('naver_id'))

# # 2. gpt로 api 접속문구를 출력

# import os
# from dotenv import load_dotenv
# from pathlib import Path
# import openai
# from openai import OpenAI

# load_dotenv()
# api_key = os.getenv('open_ai_key')

# message = input('입력사항: ')
# client = OpenAI(api_key=api_key)
# try:
#     response = client.responses.create(
#         model = 'gpt-5.6-sol',
#         instructions='요청에 간략히 답하세요',
#         input = message
# )

# except Exception as e:
#     print('에러: ',e)

# result = response.output_text
# if not result:
#     print('출력할 내용이 없습니다.')
# print(result)

# # 3.gpt를 통해 여행계획을 작성할 것
# import os
# from dotenv import load_dotenv
# from pathlib import Path
# import openai
# from openai import OpenAI

# BASE_DIR = Path(__file__).resolve().parent.parent
# ENV_FILE = BASE_DIR/'db2'/'.env'
# load_dotenv(ENV_FILE)
# api_key = os.getenv('open_ai_key')
# client = OpenAI(api_key=api_key)

# while True:
#     message = input('여행지를 입력하세요: ')
#     if message: break
#     print('입력해야 안내해 드립니다.')

# try:
#     response = client.responses.create(
#         model = 'gpt-5.6-sol',
#         instructions='''당신은 여행전문가이드입니다. 
#         여행지를 입력하면 2박3일의 여행코스와 식사할 곳, 숙소까지 제시해 줍니다.''',
#         input = message
#     )

# except Exception as e:
#     print('에러: ',e)

# result = response.output_text.strip()
# print(result)

# # 4. 경제전문가로 가정
# # 2027년 주식시세가 어떻게 될 지 알려주는 프로그램을 구현하시오.
# # 반도체주, 전력시설주, 우주항공주 각각에 대한 설명, 1000자 이내로 짧게 설명요청
# # 응답이 없으면 내용이 없다는 결과 출력하는 코드

# import os
# from dotenv import load_dotenv
# from pathlib import Path
# import openai
# from openai import OpenAI

# load_dotenv()
# api_key = os.getenv('open_ai_key')
# client = OpenAI(api_key=api_key)

# while True:
#     message = input('궁금사항을 입력하세요: ')
#     if message: break
#     print('입력을 하셔야 합니다.')
    
# try:
#     response = client.responses.create(
#         model = 'gpt-5.6-sol',
#         instructions='''
# 당신은 경제전문가입니다. 2027년 주식시장이 어떻게 될 지 전망해 주세요. 
# 특히, 반도체, 전력설비, 우주항공주에 대해서 설명해 주세요''',
#         input = message
#     )
# except Exception as e:
#     print('에러 발생:',e)

# result = response.output_text.strip()

# if not result:
#     raise RuntimeError('응답결과가 없습니다.')

# print(result)


# # 5. 오라클에 galleryList의 빈 테이블을 만들고 gallerylist.json 파일의 자료를 입력하시오.
# # 힌트 : json파일을 찾고, 읽은 다음, 테이블로 만들 항목을 지정해야 함

# import os
# import json
# from dotenv import load_dotenv
# from pathlib import Path
# import oracledb
# import pandas as pd

# BASE_DIR = Path(__file__).resolve().parent
# json_path = BASE_DIR/'gallerylist.json'

# with open(json_path, "r", encoding="utf-8") as f:
#     data = json.load(f)

# items = data['response']['body']['items']['item']
# df = pd.DataFrame(items)

# df.insert(0,'gno', range(1,len(df)+1))

# cols = [
#         "gno",
#         "galContentId",
#         "galContentTypeId",
#         "galTitle",
#         "galWebImageUrl",
#         "galCreatedtime",
#         "galModifiedtime",
#         "galPhotographyMonth",
#         "galPhotographyLocation",
#         "galPhotographer",
#         "galSearchKeyword",
# ]

# rows = [tuple(x) for x in df[cols].itertuples(index=False, name=None)]

# conn = oracledb.connect(
#     user="ora_user", password="1111", dsn="localhost:1521/XEPDB1"
# )
# cur = conn.cursor()

# sql = """
# INSERT INTO gallerylist2 (
#     gno, galContentId, galContentTypeId, galTitle, galWebImageUrl,
#     galCreatedtime, galModifiedtime, galPhotographyMonth,
#     galPhotographyLocation, galPhotographer, galSearchKeyword
# ) VALUES (
#     :1, :2, :3, :4, :5, :6, :7, :8, :9, :10, :11
# )
# """

# cur.executemany(sql, rows)
# conn.commit()
# cur.close()
# conn.close()


# # 6. 오라클에 있는 stuscore의 내용을 읽을 것-----------------------------------------------

# import os
# import oracledb
# from dotenv import load_dotenv
# from pathlib import Path
# import pandas as pd

# load_dotenv()
# conn = oracledb.connect(
#     user = os.getenv('ora_id'),
#     password = os.getenv('ora_pw'),
#     dsn = os.getenv('ora_dsn')
# )

# cursor = conn.cursor()
# sql = '''
#     select * from stuscore
# '''
# cursor.execute(sql)

# rows = cursor.fetchall()
# for row in rows:
#     print(','.join(str(col) for col in row))

# cursor.close()
# conn.close()
# # 6. 오라클에 있는 stuscore의 내용 읽기 완료-----------------------------------------------


# #  7. sql의 stuscore에서 국영수 점수가 80점 이상인 사람을 출력-----------------------------
# import os
# import oracledb
# from dotenv import load_dotenv
# from pathlib import Path

# BASE_DIR = Path(__file__).resolve().parent.parent
# ENV_FILE = BASE_DIR/'db2'/'.env'
# load_dotenv(ENV_FILE)

# conn = oracledb.connect(
#     user = os.getenv('ora_id'),
#     password = os.getenv('ora_pw'),
#     dsn = os.getenv('ora_dsn')
# )

# cursor = conn.cursor()
# sql = ''' select * from stuscore where (kor+eng+math)/3 >=80
# '''
# cursor.execute(sql)

# columns = [col[0] for col in cursor.description]
# rows = cursor.fetchall()

# row_list = []
# for row in rows:
#     data = dict(zip(columns,row))
#     row_list.append(data)
#     print(row_list)

# cursor.close()
# conn.close()

# #  7. sql의 stuscore에서 국영수 점수가 80점 이상인 사람을 출력완료--------------------------


# # 8. stuscore2에 5, 신림고, 이순신을 입력하시오.--------------------------------------------
# import os
# import oracledb
# from dotenv import load_dotenv
# from pathlib import Path

# BASE_DIR = Path(__file__).resolve().parent.parent
# ENV_FILE = BASE_DIR/'db2'/'.env'
# load_dotenv(ENV_FILE)

# conn = oracledb.connect(
#     user = os.getenv('ora_id'),
#     password = os.getenv('ora_pw'),
#     dsn = os.getenv('ora_dsn')
# )

# cursor = conn.cursor()
# sql = '''
#     INSERT INTO stuscore2 (no, name, school)
#     VALUES (:1, :2, :3)
# '''
# cursor.execute(sql, [5, '이순신', '신림고'])

# cursor.close()
# conn.commit()
# conn.close()

# # 8. stuscore2에 5, 신림고, 이순신 입력완료--------------------------------------------


# # 9. sql DB에 있는 employees, emprank를 이용해서 직원의 연봉등급을 출력하시오----------------
# # 공통컬럼이 없고, 기준을 적용하는 코드(이름, 연봉등급, 연봉을 출력)

# import os
# import oracledb
# from dotenv import load_dotenv
# from pathlib import Path

# BASE_DIR = Path(__file__).resolve().parent.parent
# ENV_FILE = BASE_DIR/'db2'/'.env'
# load_dotenv(ENV_FILE)

# conn = oracledb.connect(
#     user = os.getenv('ora_id'),
#     password = os.getenv('ora_pw'),
#     dsn = os.getenv('ora_dsn')
# )
# cursor = conn.cursor()
# sql = ''' select emp_name,emprank,salary from employees,emprank 
# where salary between low_salary and high_salary
# '''

# cursor.execute(sql)

# columns = [col[0] for col in cursor.description]
# rows = cursor.fetchall()

# row_list = []
# for row in rows:
#     data = dict(zip(columns,row))
#     if data['EMP_NAME'] is not None \
#     and hasattr(data['EMP_NAME'],'read'):
#         data['EMP_NAME'] = data['EMP_NAME'].read()
#     row_list.append(data)
    
#     print(row_list)

# cursor.close()
# conn.close()

# # 9. sql DB에 있는 employees, emprank를 이용해서 직원의 연봉등급을 출력완료------------------


# 10. SQL에 있는 member, board에서 공통으로 있는 ID를 불러와서 
# bno,nickname,btitle,bcontent,bgroup,bstep,bindent,bhit,bdate를 불러와서 게시판에 추가하라
# index페이지 상단에 게시판(ajax로 작성), 게시판2(디장고로 작성)

# -----------------------------------------------------------------------------
#  index.html 파일 수정 : -------------------------------------------------------
# <li>
            #     <a href="/board/blist/">게시판</a>
            # </li>

            # <li>
            #     <a href="/board/blist2">게시판2</a>
            # </li>

            # <li>
            #     <a href="/admin/">관리자페이지</a>

# # board/view.py 작성------------------------------------------------------------

# from django.shortcuts import render
# import os
# import oracledb
# from dotenv import load_dotenv
# from pathlib import Path
# import pandas as pd

# BASE_DIR = Path(__file__).resolve().parent.parent
# ENV_FILE = BASE_DIR/'db2'/'.env'
# load_dotenv(ENV_FILE)

# def blist(request):
#     conn = oracledb.connect(
#         user = os.getenv('ora_id'),
#         password = os.getenv('ora_pw'),
#         dsn = os.getenv('ora_dsn')
#     )
#     cursor = conn.cursor()
#     sql = '''select bno, nickname, btitle, bcontent, bgroup, bstep, bindent, bhit, bdate
#     from member a, board b where a.id = b.id'''
#     cursor.execute(sql)

#     columns = [col[0] for col in cursor.description]
#     rows = cursor.fetchall()

#     row_list = []
#     for row in rows:
#         data = dict(zip(columns,rows))
#         if row['BCONTENT'] is not None and \
#         hasattr(['BCONTENT'] ,'read'):
#             row['BCONTENT'] = row['BCONTENT'].read()
#         row_list.append(data)

#     cursor.close()
#     conn.close()
#     context = {'blist':row_list}
#     return render(request,'blist.html',context)

# # board/views.py 작성 완료-----------------------------------------------------------
# # blist.html 작성 ------------------------------------------------------------------
# <tbody>
# {% for list in blist %}
# <tr>
# <td>{{board.BNO}}</td>
# <td>{{board.NICKNAME}}</td>
# <td>{{board.BGROUP}}</td>
# ...
# <td>{{board.BDATE|date:'y-m-d'}}</td>
# </tr>
# </tbody>
# # blist.html 작성 완료----------------------------------------------------------------

# # blist2 작성 : views.py 수정-----------------------------------------------------------

# def blist2(request):
#     qs = Board.object.all()
#     context = {'blist2':qs}
#     return render(request,'blist2.html',context)

# # blist2 작성 : views.py 완료-----------------------------------------------------------

# # models.py 작성-----------------------------------------------------------------------
# from django.db import models

# class Board(models.Model):
#     bno = models.AutoField(primary_key=True)
#     nickname = models.CharField(max_length=30)
#     btitle = models.CharField(max_length=100)
#     bcontent = models.TextField()
#     bgroup = models.IntegerField(default=0)
#     bstep = models.IntegerField(default=0)
#     bindent = models.IntegerField(default=0)
#     bhit = models.IntegerField(default=0)
#     bdate = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return f"{self.bno},{self.nickname},{self.btitle},{self.bcontent}"
# # models.py 완료-----------------------------------------------------------------------

# # admin.py 작성 -------------------------------------------------------------------------
# from board.models import Board

# admin.site.register(Board)
    
# # admin.py 완료 -------------------------------------------------------------------------
# 10번 완료--------------------------------------------------------------------------------


# # 11. 초등학교 수업자료를 gpt를 통해서 작성하시오.--------------------------------------------
# # gtp 작성을 위해서는 api_key 연결, 지시사항, 입력사항, 출력

# import os
# from dotenv import load_dotenv
# from pathlib import Path
# import openai
# from openai import OpenAI

# BASE_DIR = Path(__file__).resolve().parent.parent
# ENV_FILE = BASE_DIR / 'db2'/'.env'
# load_dotenv(ENV_FILE)

# api_key = os.getenv('open_ai_key')
# client = OpenAI(api_key=api_key)
# while True:
#     message = input('학습할 주제를 입력하세요: ')
#     if message : break
#     print('입력해 주셔야 자료를 생성해 드립니다.')

# try:
#     response = client.responses.create(
#         model = 'gpt-5.6-sol',
#         instructions='당신은 초등학교 교사입니다. 제시하는 학습 주제를 받아서' \
#         '[제목],[학습목표],[학습내용],[중요 내용]의 단락으로 내용을 작성하세요.',
#         input = message,
#         max_output_tokens=1000
#     )
#     result = response.output_text.strip()

# except Exception as e:
#     raise ValueError('학습할 주제를 입력하세요.')

# print(result)

# # 11. 초등학교 수업자료를 gpt를 통해서 작성완료--------------------------------------------

# # 12. 냉장고 안에 있는 재료 2개 이상 입력해서 GPT에게 재료로 할 수 있는 요리 추천 3가지 ---------
# # 요리 추천 완료까지 걸린 시간을 출력, 입력사항이 2개 이상이면, input = {}로 해야 됨

# import os
# import time
# from pathlib import Path
# from dotenv import load_dotenv
# import openai
# from openai import OpenAI

# BASE_DIR = Path(__file__).resolve().parent.parent.parent
# ENV_FILE = BASE_DIR/'db2'/'.env'
# load_dotenv(ENV_FILE)

# api_key = os.getenv('open_ai_key')

# while True:
#     message = input('냉장고 재료를 입력하세요(예: 계란,만두): ').strip()
#     message1 = message.split(',')
#     if len(message1)<2:
#         print('재료를 입력해야 요리 추천이 가능합니다.')
#     else: break

# client = OpenAI(api_key=api_key)

# started_at = time.perf_counter()
# try:
#     response = client.responses.create(
#         model = 'gpt-5.6-sol',
#         instructions='''
#         당신은 요리 전문가입니다. 요리재료를 입력하면, 그 재료로 만들 수 있는 레시피를 3가지 추천해 주세요.
#         내용은 [요리제목],[필요 재료],[조리시간],[조리법],[대체 재료]로 작성해주세요.''',
#         input = f'{message}',
#         max_output_tokens=1000
#     )
# except Exception as e:
#     print(f"오류 : {e}")

# result = response.output_text.strip()

# finished_at = time.perf_counter()
# print(result)
# print('소요시간: finished_at-started_at')



# # 13. GPT로 프로젝트 기획에 따른 단계별 추진을 해주는 프로그램을 구현하시오. ----------------------
# # [데이터분석 프로젝트 제목],[아이디어 기획의도],[4p분석],[실행방안]으로 구성

# import os
# from pathlib import Path
# from dotenv import load_dotenv
# import openai
# from openai import OpenAI

# BASE_DIR = Path(__file__).resolve().parent.parent.parent
# ENV_FILE = BASE_DIR/'db2'/'.env'
# load_dotenv(ENV_FILE)

# api_key = os.getenv('open_ai_key')

# while True:
#     message = input('제목을 입력하세요: ').strip()
#     if message : break
#     print('제목을 입력해야 작성됩니다.')

# client = OpenAI(api_key=api_key)

# try:
#     response = client.responses.create(
#         model = 'gpt-5.6-sol',
#         instructions= '''
#             당신은 프로젝트 기획전문가입니다. 입력사항을 받아
#             [데이터분석 프로젝트 제목],[아이디어 기획의도],[4p분석],[실행방안] 단락으로 작성하세요
# ''',
#         input = message,
#         max_output_tokens=600
#     )
#     result = response.output_text.strip()

# except Exception as e:
#     print('에러: ',e)

# print(result)


# # 13. 프로젝트 기획에 따른 단계별 추진을 해주는 프로그램을 구현 완료 -------------------------


# # 14. 해외여행지를 입력해서 GPT로 여행추천을 받되, 응답을 실시간으로 받을 것. 첫 응답까지 걸린 시간과 
# # 전체 응답에 걸린 시간을 나타내고, 전체 글자수를 나타내시오. 프로그램 종료여부도 출력할 것

# import os
# import time
# from pathlib import Path
# from dotenv import load_dotenv
# import openai
# from openai import OpenAI

# BASE_DIR = Path(__file__).resolve().parent
# ENV_FILE = BASE_DIR/'db2'/'.env'
# load_dotenv(ENV_FILE)

# api_key = os.getenv('open_ai_key')

# message = input('해외여행지 입력: ').strip()

# client = OpenAI(api_key=api_key)
# started_at = time.perf_counter()

# first_delta_at=None
# pieces = []
# completed_response = None

# try:
#     response = client.responses.create(
#         model = 'gpt-5.6-sol',
#         instructions='''
#             당신은 해외여행 전문가이드입니다.
#             여행지에 해당되는 관광코스와 일정을 알려주세요.
#             작성은 [여행지],[여행지코스],[여행지설명],[일정]을 제안해 주세요.
# ''',
#         input = f'{message}',
#         max_output_tokens=600,
#         stream = True
#     )

#     for event in response:
#         if event.type == 'response.output_text.delta':
#             if first_delta_at is None:
#                 first_delta_at = time.perf_counter()

#             pieces.append(event.delta)
#             print(event.delta,end='',flush=True)
#         elif event.type == 'response.completed':
#             completed_response = event.response

# except Exception as e:
#     print('에러코드: ',e)

# finished_at = time.perf_counter()

# if completed_response is None:
#     raise RuntimeError('완료 메시지를 받지 못함')

# full_text = ''.join(pieces)

# if not full_text.strip():
#     raise RuntimeError('수집한 데이터가 없습니다.')

# print()
# print(f"첫 출력까지 걸린 시간: {first_delta_at-started_at}초")
# print(f"전체 소요시간: {finished_at-first_delta_at}")
# print(f"문장 글자 수: {len(full_text)}")

# # 14. 해외여행지를 입력해서 GPT로 여행추천을 받되, 응답을 실시간으로 받는 코드 완료

# # 15. 요리재료를 2개 이상 입력해서 레시피를 받고, 추가 및 변경할 재료를 입력하는 코드(중단할까지 계속 지속)

# import os
# import time
# from pathlib import Path
# from dotenv import load_dotenv
# import openai
# from openai import OpenAI

# # 1. 파일불러오기
# load_dotenv()
# api_key = os.getenv('open_ai_key')

# # 2. input()
# ingredients = input('냉장고 속에 있는 재료를 입력하세요. 쉼표로 구분 >>')

# # 3. client생성
# client = OpenAI(api_key=api_key)

# # 4. 모델생성
# started_at = time.perf_counter()
# first_delta_at = None
# pieces:list[str] = []
# completed_response = None

# # 이전데이터가 있는지 확인해서 있으면 이전데이터를 가지고 리턴
# ASSISTANT_INSTRUCTIONS = (
# '''당신은 요리 전문가입니다. 재료를 보고 요리제목,요리순서,대체재료 등을 알려주세요'''
# )

# # create 함수 생성 - int,float,str,bool
# def create_turn(user_input:str,previous_id:str|None):
#     request_options:dict[str,object] = {
#         'model':'gpt-5.6',
#         'instructions':ASSISTANT_INSTRUCTIONS,
#         'input':user_input,
#         'max_output_tokens':600
#     }
#     # 이전데이터가 있으면
#     if previous_id is not None:
#         request_options['previous_response_id'] = previous_id

#     response = None

#     # 모델생성후 요청
#     try:
#         response = client.responses.create(**request_options)
#     except Exception as e:
#         print('에러코드 : ',e)
#         raise

#     if response is None or not(response.output_text or '').strip():
#         raise RuntimeError('응답이 없습니다.')

#     return response

# if ingredients:
#     try:
#         while True:
#             response = create_turn(ingredients, completed_response.id \
#                                    if completed_response is not None else None,)
#             completed_response = response
#             print()
#             print(response.output_text.strip())

#             ingredients = input('추가 및 변경 재료를 입력하세요:  (종료 : q)')
#             if not ingredients or ingredients.lower() == 'q':
#                 break

#     except Exception as e:
#         print('오류 발생',e)
# else: print('재료를 입력해 주세요.')

# # 15. 멅티턴 완료------------------------------------------------------------------------

# 16. 기업형 LLM모형을 작성하라. 학습활동