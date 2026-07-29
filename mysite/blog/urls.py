from django.urls import path
from . import views
app_name = 'blog'
urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('blog/', views.post_list, name='post_list_blog'),
    path('create/', views.post_create, name='post_create'),
    path(
        '<int:post_id>/share/',
        views.post_share,
        name='post_share'
    ),
    path(
        '<int:year>/<int:month>/<int:day>/<slug:post>/',
        views.post_detail,
        name='post_detail'
    ),
    path(
        'tag/<slug:tag_slug>/',
        views.post_list,
        name='post_list_by_tag'
    ),
    path(
    'search/',
    views.post_search,
    name='post_search'
    ),

]