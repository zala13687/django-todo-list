from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name= 'login'),
    path('logout/', views.logout_view, name= 'logout'),
    path('list/', views.list_todos_or_add_new, name='todo_list'),
    path('<int:todo_id>/complete/', views.complete_todo, name='complete_item'),
    path('delete/completed/', views.delete_completed_todos, name='delete_completed'),
    path('delete/all/', views.delete_all_todos, name='delete_all'),

]