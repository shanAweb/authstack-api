from django.http import JsonResponse

def root(request):
    return JsonResponse({
        "message": "Auth Stack",
        "status": "healthy",
        "/docs" : "API documentation"
    })

