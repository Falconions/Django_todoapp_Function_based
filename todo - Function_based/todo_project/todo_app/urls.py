from django.urls import path
from . import views

urlpatterns = [

    path("", views.task_list, name="task_list"),
    path('create/', views.create, name="create"),
    path("update/<int:task_id>/", views.update_task, name="update"),
    path('delete/<int:task_id>/', views.delete, name="delete"),

]