from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CommentViewSet, GroupViewSet, PostViewSet

router = DefaultRouter()
router.register(r'posts', PostViewSet, basename='posts')
router.register(r'groups', GroupViewSet, basename='groups')

# Вручную определяем вложенные маршруты для комментариев
comment_list = CommentViewSet.as_view({
    'get': 'list',
    'post': 'create',
})
comment_detail = CommentViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy',
})

urlpatterns = [
    path('', include(router.urls)),
    path(
        'posts/<int:post_pk>/comments/',
        comment_list,
        name='post-comments-list',
    ),
    path(
        'posts/<int:post_pk>/comments/<int:pk>/',
        comment_detail,
        name='post-comments-detail',
    ),
]
