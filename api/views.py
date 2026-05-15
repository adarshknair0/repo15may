from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "message": "Django Production App Running"
    })

def health(request):
    return JsonResponse({
        "status": "healthy"
    })