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
from cook_recom.models import Board


BASE_DIR = Path(__file__).resolve().parents[3]
ENV_FILE = BASE_DIR/'db2'/'.env'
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
        '''냉장고에 있는 재료 이미지를 첨부하면 자세히 분석해서 
        그 재료로 요리할 수 있는 레시피를 2개를 제시해 주세요.
        레시피는 [요리제목],[요리재료],[요리시간],[요리방법]의 내용으로 해주세요.'''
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

    if request.method == "POST":
        btitle = (request.POST.get('btitle') or '').strip()
        bcontent = (request.POST.get('bcontent') or '').strip()
        bfile = request.FILES.get('bfile')

        is_async = request.headers.get('X-Requested-With') == 'XMLHttpRequest'

        if not btitle and is_async:
            return JsonResponse({'ok': False, 'error': '제목을 입력해 주세요.'}, status=400)

        qs = Board.objects.create(btitle=btitle, bcontent=bcontent, bfile=bfile)

        ai_result = ''
        ai_error = ''
        if bfile:
            try:
                ai_result = analyze_image(qs.bfile.path, bcontent=bcontent)
                if hasattr(qs, 'analysis'):
                    qs.analysis = ai_result
                    qs.save(update_fields=['analysis'])
            except (UnidentifiedImageError, Exception) as e:
                ai_error = str(e)
                print('에러:', e)

        if is_async:
            return JsonResponse({
                'ok': True,
                'bno': qs.bno,
                'btitle': qs.btitle,
                'bfile_url': qs.bfile.url if qs.bfile else '',
                'ai_result': ai_result,
                'ai_error': ai_error,
            })

        context = {
            'temp': 1,
            'board': qs,
            'ai_result': ai_result,
            'ai_error': ai_error,
        }
        return render(request, 'bwrite.html', context)

def bview(request, bno=None):
    target_bno = bno or request.GET.get('bno')
    qs = Board.objects.filter(bno=target_bno).first() if target_bno else None
    ai_result = ''
    ai_error = ''
    is_async = request.headers.get('X-Requested-With') == 'XMLHttpRequest'

    if not qs:
        if is_async:
            return JsonResponse({'ok': False, 'error': '게시글을 찾을 수 없습니다.'}, status=404)
        return render(request, 'bview.html', {
            'board': None,
            'ai_result': '',
            'ai_error': '게시글을 찾을 수 없습니다.',
        })

    if request.method == 'POST':
        bfile = request.FILES.get('bfile')
        if bfile:
            qs.bfile = bfile
            qs.save(update_fields=['bfile'])
            try:
                ai_result = analyze_image(qs.bfile.path, bcontent=qs.bcontent or '')
                if hasattr(qs, 'analysis'):
                    qs.analysis = ai_result
                    qs.save(update_fields=['analysis'])
            except (UnidentifiedImageError, Exception) as e:
                ai_error = str(e)
                print('에러:', e)
        else:
            ai_error = '분석할 이미지를 선택해 주세요.'

        if is_async:
            return JsonResponse({
                'ok': True,
                'bno': qs.bno,
                'bfile_url': qs.bfile.url if qs.bfile else '',
                'ai_result': ai_result,
                'ai_error': ai_error,
            })

    if not ai_result and not ai_error:
        if hasattr(qs, 'analysis') and qs.analysis:
            ai_result = qs.analysis
        elif qs.bfile:
            try:
                ai_result = analyze_image(qs.bfile.path, bcontent=qs.bcontent or '')
                if hasattr(qs, 'analysis'):
                    qs.analysis = ai_result
                    qs.save(update_fields=['analysis'])
            except (UnidentifiedImageError, Exception) as e:
                ai_error = str(e)
                print('에러:', e)

    context = {
        'board': qs,
        'ai_result': ai_result,
        'ai_error': ai_error,
    }
    return render(request, 'bview.html', context)
