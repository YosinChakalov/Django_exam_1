from django.urls import path

from .views import *

urlpatterns = [
    path('adduser/',create_user,name='created-user'),
    path('home/',home,name='home'),
    path('listuser/',user_list,name='list-user'),
    path('addvideo/',create_post,name='created-post'),
    path('listpost/',post_list,name='list-post'),
    path('updatepost/<int:id>',update_post,name='update-post'),
    path('delpost/<int:id>',delete_post,name='delete-post'),
    path('updateuser/<int:id>',update_user,name='update-user'),
    path('deluser/<int:id>',delete_user,name='delete-user'),
    path('post/<int:id>/', post_detail, name='post-detail'),
    path('user/<int:id>/', user_detail, name='user-detail'),

]
