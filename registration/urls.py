from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/submit/', views.submit_application, name='submit_application'),
    path('api/applicants/', views.get_applicants, name='get_applicants'),
    path('api/update-status/<int:pk>/', views.update_status, name='update_status'),
]