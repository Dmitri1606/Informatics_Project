from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_search, name='search'),
    path('<int:pk>/', views.course_detail, name='detail'),
    path('recommendations/', views.course_recommendations, name='recommendations'),
    path('create/', views.CourseCreateView.as_view(), name='course_create'),  # новая строка
]