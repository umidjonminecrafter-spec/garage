from django.urls import path
from .views import index,garaj,level,contact
urlpatterns = [
    path('', index, name='index'),
    path('garaj/<int:id>/', garaj, name='garaj'),
    path('latest/<int:id>/', level, name='level'),
    path('contact/', contact, name='contact'),

]