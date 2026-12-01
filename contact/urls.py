from django.urls import path
from contact import views

app_name = 'contact'

urlpatterns = [

    # outros 
    path('', views.index, name='index'),
    path('search', views.search, name='search'),

    # relativos aos contatos
    path('<int:contact_id>/', views.contact, name='contact'),
    path('<int:contact_id>/update', views.update, name='update'),
    path('<int:contact_id>/delete', views.delete, name='delete'),
    path('contact/create/', views.create, name='create'),

    # relativos ao usuário
    path('user/create/', views.register, name='register'),
    path('user/login/', views.login_view, name='login'),
    path('user/logout/', views.logout_view, name='logout'),
    path('user/update/', views.user_update, name='user_update'),
]