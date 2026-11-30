# 환경변수 env파일을 불러서 naver id를 출력하시오

import os
from dotenv import load_dotenv

load_dotenv
print('naver id:',os.getenv('naver_id'))
