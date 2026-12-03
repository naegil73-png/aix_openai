import os
from pathlib import Path
from django.conf import settings
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import render
from dotenv import load_dotenv
from openai import OpenAI
from PIL import Image, UnidentifiedImageError
import mimetypes
import base64
from board.models import Board


BASE_DIR = Path(__file__).resolve().parents[3]
ENV_FILE = BASE_DIR/'.env'
load_dotenv(ENV_FILE)
allowed_mime_types = {'jpeg','png','webp'}
max_image_bytes = 10*1024*1024
LAB_DIR = Path(__file__).resolve().parent
api_key = os.getenv('open_ai_key')
if not api_key:
    print('api_key가 설정되어 있지 않습니다.')

model = 'gpt-5.6'
image_model = 'gpt-image2'

def analyze_image(file_path,bcontent=''):
    if not api_key:
        raise ValueError('api_key가 설정되어 있지 않습니다.')

    path_obj = Path(file_path)
    if not path_obj.is_file():
        raise FileNotFoundError('첨부된 이미지 파일을 찾을 수 없습니다.')

    file_size = path_obj.stat().st_size
    if file_size == 0 or file_size > max_image_bytes:
        raise ValueError('이미지 크기를 1~10MB로 해주세요.')
    
    with Image.open(path_obj) as img:
        fmt = (img.format or '').lower()

    if fmt not in allowed_mime_types:
        raise ValueError("지원되는 파일만 입력하세요.")
    mime_type = f'image/{fmt}'


    with open(path_obj,'rb') as img_file:
        img_bytes = img_file.read()

    b64_data = base64.b64encode(img_bytes).decode('utf-8')
    image_url = f'data:{mime_type};base64,{b64_data}'

    prompt = (
        '첨부된 이미지를 자세히 분석해서 핵심 내용, 주요 요소, '
        '분위기, 글자가 있다면 텍스트를 요약해 주세요.'
    )

    if bcontent:
        prompt += f"\n\n작성자 메모 : {bcontent}"

    client = OpenAI(api_key=api_key)
    response = client.responses.create(
        model=model,
        input=[
            {
                'role':'user',
                'content':[
                    {'type':'input_text','text':prompt},
                    {'type':'input_image','image_url':image_url},
                ]
            }
        ]
    )

    return (response.output_text or '').strip() or '분석결과가 비어있습니다.'

def blist(request):
    qs = Board.objects.all().order_by('-bno')
    context = {'list':qs}
    return render(request, 'blist.html', context)

def bwrite(request):
    if request.method == "GET":
        return render(request, 'bwrite.html')
    elif request.method == "POST":
        btitle = request.POST.get('btitle')
        bcontent = request.POST.get('bcontent')
        bfile = request.FILES.get('bfile')

        qs = Board.objects.create(btitle=btitle,bcontent=bcontent,bfile=bfile)

        ai_result = ''
        ai_error = ''
        if bfile:
            try:
                ai_result = analyze_image(qs.bfile.path,bcontent=bcontent or '')
                if hasattr(qs, 'bai_result'):
                    qs.bai_result = ai_result
                    qs.save(update_fields=['bai_result'])
            except (UnidentifiedImageError, Exception) as e:
                ai_error = str(e)
                print('에러',e)

        context = {
            'temp': 1,
            'board': qs,
            'ai_result': ai_result,
            'ai_error': ai_error,
        }
        return render(request, 'bwrite.html', context)

def bview(request,bno=None):
    target_bno = bno or request.GET.get('bno')
    qs = Board.objects.filter(bno=target_bno).first() if target_bno else None
    ai_result = ''
    ai_error = ''

    if qs:
        if request.method == 'POST':
            bfile = request.FILES.get('bfile')
            if bfile:
                qs.bfile = bfile
                qs.save(update_fields=['bfile'])
                try:
                    ai_result = analyze_image(qs.bfile.path, bcontent=qs.bcontent or '')
                    if hasattr(qs, 'bai_result'):
                        qs.bai_result = ai_result
                        qs.save(update_fields=['bai_result'])
                except (UnidentifiedImageError, Exception) as e:
                    ai_error = str(e)
                    print('에러:', e)
            else:
                ai_error = '분석할 이미지를 선택해 주세요.'

        if not ai_result and not ai_error:
            if hasattr(qs, 'bai_result') and qs.bai_result:
                ai_result = qs.bai_result
            elif qs.bfile:
                try:
                    ai_result = analyze_image(qs.bfile.path, bcontent=qs.bcontent or '')
                    if hasattr(qs, 'bai_result'):
                        qs.bai_result = ai_result
                        qs.save(update_fields=['bai_result'])
                except (UnidentifiedImageError, Exception) as e:
                    ai_error = str(e)
                    print('에러:', e)

    context = {
        'board': qs,
        'ai_result': ai_result,
        'ai_error': ai_error,
    }
    return render(request, 'board/bwrite.html',context)