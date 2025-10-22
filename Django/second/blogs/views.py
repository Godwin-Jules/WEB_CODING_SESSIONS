import json
from django.shortcuts import render

from second.settings import BASE_DIR

# Create your views here.

def retrieve_data() -> list[dict]:
    data_path = BASE_DIR / 'blogs' / 'data.json'
    try:
        with open(data_path, '+r') as data:
            datas = json.load(data)
            return datas['posts']
    except:
        print('The file does not exist')
        return []


def home(request):
    return render(request, 'blogs/index.html')


def blogs(request):
    blogs = retrieve_data()

    return render(request, 'blogs/blogs.html', {
        "posts": blogs,
    })


def single_blog(request, post_title):
    all_posts = retrieve_data()
    for post in all_posts:
        if post['title'].upper() == post_title.upper():
            return render(request, 'blogs/single_post.html', {
                'post': post
            })

    return render(request, 'blogs/single_post.html', {
        'post': {}
    })
