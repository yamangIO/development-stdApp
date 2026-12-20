from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('student/<int:pk>/edit/', views.edit_student, name='edit_student'),
    path('student/<int:pk>/delete/', views.delete_student, name='delete_student'),
]
