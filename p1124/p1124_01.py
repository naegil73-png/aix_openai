# 환경변수 env파일을 불러서 naver id를 출력하시오
# load_dotenv()는 작업파일 기준 폴더의 상,하위 폴더는 자동으로 찾기 때문에 Path문이 필요없음. 옆 폴더에 있으면 Path로 찾아야 함

import os
from dotenv import load_dotenv

# .env 파일을 불러오기
load_dotenv()
print('api key : ', os.getenv('open_ai_key'))
print('naver id : ', os.getenv('naver_id'))

