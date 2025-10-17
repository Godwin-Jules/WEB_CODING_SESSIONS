from django.urls import path
from .views import blogs, home



urlpatterns = [
    path('', home, name='blogs_homepage'),
    path('list/', blogs, name='all_blogs')
]