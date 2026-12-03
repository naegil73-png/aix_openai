from django.shortcuts import render
import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai
from openai import OpenAI,OpenAIError
import base64
from urllib.parse import urlparse
import mimetypes
from io import BytesIO
from PIL import Image,UnidentifiedImageError


BASE_DIR = Path(__file__).resolve().parents[3]
ENV_FILE = BASE_DIR/'.env'
load_dotenv(ENV_FILE)
allowed_mime_types = {'image/jpeg','image/png','image/webp'}
max_image_bytes = 10*1024*1024
LAB_DIR = Path(__file__).resolve().parent
api_key = os.getenv('open_ai_key')
if not api_key:
    print('api_key가 설정되어 있지 않습니다.')

model = 'gpt-5.6'
image_model = 'gpt-image2'

def image_board_view(request):
    analysis_result = None
    error_message = None
    image_preview_url = None
    title = ""
    content = ""

    if request.method == "POST":
        title = request.POST.get('title','').strip()  
        content = request.POST.get('content','').strip()  
        uploaded_file = request.FILES.get('image')

        try:
            if not uploaded_file:
                raise ValueError('이미지를 첨부해 주세요.')

            if uploaded_file.size == 0 or uploaded_file.size > max_image_bytes:
                raise ValueError('이미지 크기를 1~10MB로 해주세요.')
            image_bytes = uploaded_file.read()
            mime_type = (
                uploaded_file.content_type
                or mimetypes.guess_type(uploaded_file.name)[0]
                or ""
            ).lower

            if mime_type not in allowed_mime_types:
                raise ValueError("지원되는 파일만 입력하세요.")

            b64_data = base64.b64encode(image_bytes).decode('utf-8')
            image_preview_url = f'data:{mime_type}:base64,{b64_data}'

            client = get_openai_client()
            prompt = '''첨부된 이미지를 자세히 분석해서 핵심 내용, 주요 요소,
            분위기, 글자가 있다면 텍스트를 요약해 주세요'''

            if content:
                prompt += f"\n\n작성자 메모 : {content}"

            response = client.response.create(
                model = 'gpt-5.6',
                input=[
                    {
                        'role':'user',
                        'content':[
                            {'type': 'input-text','text':prompt},
                            {'type':'input_image','image_url':image_preview_url},
                        ]
                    }
                ]
            )
            analysis_result = (response.output_text or "").strip() or '분석결과가 비어있습니다.'

        except Exception as e:
            print("에러:",e)
        
    return render(request, 'blist.html',{'title':title,'content':content,
                                        'image_preview_url':image_preview_url,'analysis_result':analysis_result,
                                        'error_message':error_message},)


# json형태로 전달
def bopenAi(request):
    client = OpenAI(api_key=api_key)
    response = client.responses.create(

    )


    
    # open ai api모델 전달
    # response
    return 'response.output_text'

def blist(request):
