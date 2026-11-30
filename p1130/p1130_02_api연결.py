# 냉장고 안에 들어 있는 재료를 입력해서 
# 해당되는 요리를 추천받는 프로그램 구현

import os
from dotenv import load_dotenv
from pathlib import Path
import openai
from openai import OpenAI

load_dotenv()
