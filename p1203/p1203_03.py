# 경주에 대한 여행포스터를 생성하시오.
# 파일이름은 직접 입력
# 

# 이미지 생성
import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI,OpenAIError

import base64
from urllib.parse import urlparse

# 이미지생성관련 ----------------------------------
import base64
import binascii
from io import BytesIO  #메모리에서 이미지를 체크할수 있는 라이브러리/파일다운로드
from PIL import Image,UnidentifiedImageError # 이미지 열기,크기 체크 / 인식오류처리

# 1. 파일불러오기
# 파일저장위치 확인
LAB_DIR = Path(__file__).resolve().parent          # C:\workspace\aix_openai\p1203
BASE_DIR = Path(__file__).resolve().parent.parent  # C:\workspace\aix_openai
# outputs폴더는 없는 상태 - 생성후 저장
OUTPUT_DIR = Path(__file__).resolve().parent/'outputs' # C:\workspace\aix_openai\p1203\outputs

load_dotenv()
api_key = os.getenv('open_ai_key')

# 2. client 생성
client = OpenAI(api_key=api_key)

model = 'gpt-image-2'
image_size = '1536x1024'
EXPECTED_SIZE = (1536,1024)  # 생성된 이미지 사이즈 확인
max_image_bytes = 10*1024*1024  # 업로드 이미지 크기 10MB
image_quality = 'medium'     # 이미지 생성 품질
base_image_path = OUTPUT_DIR/'tour_gyeongju.png'  # 이미지 저장경로 및 파일이름
poster_prompt = '''
경주 역사유적 및 문와재에 대한 배경 일러스트.
고풍스러우면서도 고급스런 이미지의 배경, 시간을 건너온 듯한 문화재와 유적이 조화스럽게 배치되어 있다.
휴양을 찾는 관광객들을 매료할 수 있는 분위기가 풍기며, 문화재 주위로는 경주의 자연경관이 배치되어
문화와 자연의 조화를 만끽할 수 있음을 보는 이로 하여금 느낄 수 있게 한다.
친근하지만, 조금 낯설고 신선한, 화려한 듯하지만 조화미를 갖춘 듯한 느낌이 그림 전체를 감싸고 있다.
그림에 글씨를 넣을 수 있으나, 맞춤법이 틀리지 않도록 유의하세요.
'''.strip()

#---------------------------------------------------
# 입력정보 : 로컬이미지 경로 체크
def resolve_local_path(raw_path:str) -> Path:
    cleaned_path = raw_path.strip().strip('"').strip("'")
    if not cleaned_path:
        raise ValueError('원본 이미지 경로를 입력해 주세요.')

    candidate = Path(cleaned_path).expanduser() # 실제 경로로 변환
    if not candidate.is_absolute(): # 절대경로인지 확인
        candidate = LAB_DIR / candidate
    resolved = candidate.resolve()
    if not resolved.is_file():
        raise ValueError('원본 이미지 경로를 입력해 주세요.')
    return resolved

#-----------------------------------------------------------
# 이미지 파일 형식 체크
def detect_image_mime(image_bytes:bytes) -> str:
    # 파일 확장자가 제대로 되어 있는지 확인 jpg,png.webp 3가지
    # endwith('.jpg') -> .png
    if image_bytes.startswith(b"\xff\xd8\xff"):  # jpg:byte코드 시작
        return 'image/jpeg'
    if image_bytes.startwith(b"\x89PNG\r\n\x1a\n"): # png
        return 'image/png'
    if (
        len(image_bytes) >=12
        and image_bytes.startwith(b"RIFF")
        and image_bytes[8:12] == b"WEBP"
    ):
        return 'image/webp'

    raise ValueError ('실제 형식이 jpg,png,webp가 아닙니다. 제대로 된 이미지를 등록해 주세요.')


#---------------------------------------------------------
# 프로그램 시작
def main() -> None:
    try:
        mode = input('입력방식을 선택하세요.(url/file): ').strip().lower()
        effort = input(
            '추론수정을 선택하세요.(low/medium/high, 기본 medium): ').strip().lower()
        detail = input(
            '세부수준을 선택하세요.(auto/low/high/original, 기본 high): ').strip().lower()
        effort = effort or 'medium'
        detail = detail or 'high'

        # 이미지 링크 입력 / url 또는 file
        if mode == 'url':
            # http,https인지 확인, location 포함되어 있는지 확인
            image_source = validate_web_url(input('이미지 url입력 : '))
        elif mode == 'file':
            # 상대경로이면 절대경로로 변경, jpg,png,webp인지 체크
            image_path = resolve_local_path(input('로컬 이미지 경로입력 : '))
            # base64 변경
            image_source = to_data_url(image_path)
        else:
            raise ValueError('입력방식은 url 또는 file 만 가능합니다.')

        # 모델 전달 - openai 데이터 전달 / 분석결과,경과시간,사용토큰수
        result,elapsed,reasoning_tokens = analyze_image(
            image_source = image_source,
            effort = effort,
            detail = detail,
        )

        # 출력부분
        print()
        print('[분석결과]')
        print(result)
        print('[추론수준]')
        print(effort)
        print('[이미지 세부수준]')
        print(detail)
        print('[소요시간]')
        print(f"{elapsed:2f}초")
        print('[추론토큰]')
        print(reasoning_tokens)


    except Exception as e:
        print(f'에러코드 : {e}')

# 3. 모델 속성설정
model = 'gpt-image-2'
image_size = '1536x1024'
EXPECTED_SIZE = (1536,1024)  # 생성된 이미지 사이즈 확인
max_image_bytes = 10*1024*1024  # 업로드 이미지 크기 10MB
image_quality = 'medium'     # 이미지 생성 품질
base_image_path = OUTPUT_DIR/'tour_gyeongju.png'  # 이미지 저장경로 및 파일이름
poster_prompt = '''
경주 역사유적 및 문와재에 대한 배경 일러스트.
고풍스러우면서도 고급스런 이미지의 배경, 시간을 건너온 듯한 문화재와 유적이 조화스럽게 배치되어 있다.
휴양을 찾는 관광객들을 매료할 수 있는 분위기가 풍기며, 문화재 주위로는 경주의 자연경관이 배치되어
문화와 자연의 조화를 만끽할 수 있음을 보는 이로 하여금 느낄 수 있게 한다.
친근하지만, 조금 낯설고 신선한, 화려한 듯하지만 조화미를 갖춘 듯한 느낌이 그림 전체를 감싸고 있다.
그림에 글씨를 넣을 수 있으나, 맞춤법이 틀리지 않도록 유의하세요.
'''.strip()

#--------------------------------------------
# Open AI 에서 이미지전달파일은 Base64코드로 넘어옴, 실제 png파일 변환
def decode_png(image_base64:str|None,expected_size:tuple[int,int]) -> bytes:
    if not image_base64:
        raise ValueError('이미지가 없습니다. 확인하시기 바랍니다.')

    # 이미지 변환
    try:
        # 파이썬에서 제공하는 b64decode 사용
        # base64코드를 이미지로 변환 / validate=True : 검증확인
        # 파일로 저장하기 전 단계
        image_bytes = base64.b64decode(image_base64, validate=True)
    except Exception as e:
        raise ValueError(f'Base64 디코딩 실패: {0}') from e
        print(f'에러코드 : {e}')

    # 이미지 확인
    try:
        with Image.open(BytesIO(image_bytes)) as image:
            image.load()
            if image.format != 'PNG':
                raise ValueError('반환된 이미지가 PNG 형식이 아닙니다.')
            if image.size != expected_size: # 이미지 크기 확인
                raise ValueError(f'반환 이미지 크기가 다릅니다. :{image.size}')
    except Exception as e:
        print(f'에러코드 : {e}')

    return image_bytes


# 이미지 생성해달라고 모델전달 / 이미지 저장한 위치 전달
def generate_poster() -> Path:
    started_at = time.perf_counter() # 시작시간
    # reponse = client.responses.create() # 검색내용 전달받음
    result = client.images.generate(      # 이미지생성 전달받음
        model = model,
        prompt = poster_prompt,
        size = image_size,
        quality = image_quality,
        output_format = 'png',
    )

    # result 이미지코드를 분리
    image_item = result.data[0] if result.data else None
    # if result.data:
    #     image_item = result.data[0]
    # else:
    #     image_item = None

    # image_item에서 base64코드를 분리
    image_base64 = getattr(image_item,'b64_json',None)
    # result받은 base64코드값,(1536,1024)
    image_bytes = decode_png(image_base64,EXPECTED_SIZE)

    # 파일저장
    # 폴더생성 - 상위폴더가 없으면 그것도 생성, 폴더가 존재하면 에러를 내지 말고 스킵
    OUTPUT_DIR.mkdir(parents=True,exist_ok=True)
    base_image_path.write_bytes(image_bytes)  # 파일저장(outputs/'image_science.png')
    finished_at = time.perf_counter() - started_at


    # 출력화면
    print(f'생성파일 : {base_image_path.resolve()}')
    print(f'이미지 크기 : {image_size}')
    print(f'생성 품질 : {image_quality}')
    print(f'소요시간 : {finished_at}')

    return base_image_path  # 이미지 저장위치 리턴 Path


# 실행
def main() -> None:
    try:
        generate_poster() # 프로그램 실행
    except Exception as e:
        print('에러코드 : {e}')

# 해당파일에서 바로 실행을 하면 main() 함수를 실행
if __name__ == '__main__':
    main()