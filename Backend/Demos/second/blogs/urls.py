from django.urls import path
from .views import blogs, home, single_blog



urlpatterns = [
    path('', home, name='blogs_homepage'),
    path('list/', blogs, name='all_blogs'),
    path('list/<str:post_title>/', single_blog, name='single_post'),
]