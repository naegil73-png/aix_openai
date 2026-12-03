# 음성파일을 올리면 음성을 text문자로 변환 저장해주는 코드

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI,OpenAIError
#-------------------------------------------------------------
import wave # wave파일(음성파일) 정보확인 가능한 모듈

# 1.변수지정
LAB_DIR = Path(__file__).resolve().parent
BASE_DIR = LAB_DIR.parent
INPUT_PATH = LAB_DIR/'input'/'meeting_sample.wav'       # 음성파일 위치

OUTPUT_DIR = LAB_DIR/'outputs'
BASELINE_PATH = OUTPUT_DIR/'base.txt'                   # 음성파일을 txt파일로 저장

# 음성파일 25mb이하
MAX_AUDIO_BYTES = 25_000_000 # 25mb
SURPPORTED_SUFFIXES = {'.mp3','.mp4','.mpeg','mpga','m4a','.wav','.webm'} # 음성파일 형식

# ---------------------------------------------------------------
# 2.파일불러오기/openAI연결
def create_client() -> OpenAI:   # OpenAI부분은 안 넣어도 됨
    load_dotenv(BASE_DIR/'.env')
    api_key = os.getenv('open_ai_key')
    return OpenAI(api_key=api_key)

client = create_client()
print(client)

# ---------------------------------------------------------------

# 음성파일 체크 - 지원형식, 크기, 정보 반환
def validate_audio_file() -> dict[str,int|float]:
    if not INPUT_PATH.is_file():
        raise FileNotFoundError('파일이 존재하지 않습니다.')

    suffix = INPUT_PATH.suffix.lower()      # 파일확장자를 가져옴. aaa.wav -> wav

    # 파일 확장자 체크
    if suffix not in SURPPORTED_SUFFIXES:
        raise ValueError('지원되는 오디오가 아닙니다.')

    size_bytes = INPUT_PATH.stat().st_size # 파일 속성: 파일 크기

    if size_bytes > MAX_AUDIO_BYTES:
        raise ValueError('오디오 파일은 25mb이하여야 합니다.')

    # 음성파일 확인
    metadata:dict[str,int|float] = {'size_bytes':size_bytes} # :dict 안써도 됨
    if suffix == 'wav':   # 확장자명이 wav파일이면
        try:
            # 오디오 정보 추출
            with wave.open(str(INPUT_PATH),'rb') as wav_file:
                frame_rate = wav_file.getframerate()    #초당 샘플링(예: 44,000hz)
                frame_count = wav_file.getnframes()



        except Exception as e:
            print(f'에러코드:{e}')