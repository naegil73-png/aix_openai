# ... existing code ...
from django.http import JsonResponse
from django.shortcuts import render
from blist.models import Board


def save_recipe(request):
    """
    POST 요청이 오면 추천 레시피 정보를 안전하게 꺼내 Board 모델에 저장합니다.
    AJAX(fetch) 요청이면 JSON 응답을 반환하고, 일반 폼/GET 요청이면
    최신순(bno 내림차순) 목록을 'boards' 키로 담아 blist.html을 렌더링합니다.
    """
    is_ajax = request.headers.get("x-requested-with") == "XMLHttpRequest" or (
        "application/json" in request.headers.get("accept", "") # 요청 헤더의 X-Requested-With 값이 XMLHttpRequest와 같거나, Accept 헤더 안에 'application/jsonapplication/json(주고받는 형식이 json)'이 들어 있으면 is_ajax에 True를 넣어라
    )

    if request.method == "POST":
        try:
            # 값이 None이거나 누락되어도 AttributeError가 나지 않도록 안전 처리
            title = (request.POST.get("title") or "").strip()
            ingredient = (request.POST.get("ingredient") or "").strip()
            need_ingr = (request.POST.get("need_ingr") or "").strip()
            image = request.FILES.get("image") or (request.POST.get("image") or "").strip()
            content = (request.POST.get("content") or "").strip()
            cooking_time = (request.POST.get("cooking_time") or "").strip()

            if title:
                # Board 모델에 실제 존재하는 필드만 전달해 FieldDoesNotExist 방지
                model_fields = {
                    f.name for f in Board._meta.get_fields() if hasattr(f, "attname") # f가 실제 테이블 컬럼이름이라면, Board에 있는 모든 필드(컬럼이름)를 가져와서 f.name에 저장하라. 컬럼이름을 가져와서 f.name에 저장하라는 의미
                }
                create_kwargs = {}

                if "title" in model_fields:
                    create_kwargs["title"] = title
                if "ingredient" in model_fields:
                    create_kwargs["ingredient"] = ingredient
                if "need_ingr" in model_fields:
                    create_kwargs["need_ingr"] = need_ingr
                if "image" in model_fields:
                    create_kwargs["image"] = image
                if "content" in model_fields:
                    create_kwargs["content"] = content
                if "cooking_time" in model_fields:
                    create_kwargs["cooking_time"] = cooking_time

                # 동일 제목의 추천 레시피가 연달아 중복 생성되지 않도록 확인 후 저장
                existing = Board.objects.filter(title=title).first()
                if existing:
                    for k, v in create_kwargs.items():
                        setattr(existing, k, v)
                    existing.save()
                    saved_obj = existing
                else:
                    saved_obj = Board.objects.create(**create_kwargs)

                if is_ajax:
                    return JsonResponse(
                        {"status": "ok", "id": saved_obj.pk, "title": saved_obj.title}
                    )
            elif is_ajax:
                return JsonResponse(
                    {"status": "skipped", "reason": "empty title"}, status=400
                )
        except Exception as e:
            print("에러 발생:", e)
            if is_ajax:
                return JsonResponse({"status": "error", "message": str(e)}, status=500)

    try:
        qs = Board.objects.order_by("-bno")
    except Exception as e:
        print("목록 조회 에러:", e)
        qs = Board.objects.all()

    context = {
        "boards": qs,
    }
    return render(request, "blist.html", context)