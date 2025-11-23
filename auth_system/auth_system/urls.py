from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('api/', include([
        path('', include('user.urls')),
        path('resources/', include('resources.urls')),
        
        path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    ])),
]
