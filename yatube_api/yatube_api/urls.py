from django.contrib import admin
from django.urls import include, path
from rest_framework.authtoken import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/api-token-auth/', auth_views.obtain_auth_token),
    path('api/v1/', include('api.urls')),
]
