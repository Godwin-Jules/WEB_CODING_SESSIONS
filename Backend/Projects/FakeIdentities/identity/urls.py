from django.urls import path
from .views import all_identities, homepage, single_identity

app_name = 'identities'

urlpatterns = [
    path('', homepage, name='home_page'),
    path('identities/', all_identities, name='all_identities'),
    path('identities/<int:id>/', single_identity, name='single_identity')
]
