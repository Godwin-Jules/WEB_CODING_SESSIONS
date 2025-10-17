from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'blogs/index.html')

def blogs(request):
    blogs = [
        {
            'image': 'image_1.png',
            'title': 'Ma première publication',
            'excerpt': 'Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sunt exercitationem quia quaerat? Excepturi labore dolores, nesciunt ullam sunt incidunt neque dicta quam animi adipisci et sint vel? Pariatur, necessitatibus quos!'
        },
        {
            'image': 'image_2.png',
            'title': 'Mes vacances au USA en 2030',
            'excerpt': 'Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sunt exercitationem quia quaerat? Excepturi labore dolores, nesciunt ullam sunt incidunt neque dicta quam animi adipisci et sint vel? Pariatur, necessitatibus quos!'
        },
        {
            'image': 'image_3.png',
            'title': 'La joie d\'être un étudiant à EPL',
            'excerpt': 'Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sunt exercitationem quia quaerat? Excepturi labore dolores, nesciunt ullam sunt incidunt neque dicta quam animi adipisci et sint vel? Pariatur, necessitatibus quos!'
        },
        {
            'image': 'image_4.png',
            'title': 'Le plaisir d\'aller à IAI',
            'excerpt': 'Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sunt exercitationem quia quaerat? Excepturi labore dolores, nesciunt ullam sunt incidunt neque dicta quam animi adipisci et sint vel? Pariatur, necessitatibus quos!'
        }
    ]

    return render(request, 'blogs/blogs.html', {
        "posts": blogs,
        'nbre_blogs': 3
    })