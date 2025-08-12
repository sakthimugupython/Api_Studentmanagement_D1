"""
URL configuration for student_management project.
"""
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET"])
def api_root(request):
    return JsonResponse({
        'message': 'Welcome to Student Management API',
        'endpoints': {
            'students': '/api/students/',
            'admin': '/admin/'
        }
    })

urlpatterns = [
    path('', api_root, name='api-root'),
    path('admin/', admin.site.urls),
    path('api/', include('students.urls')),
]
