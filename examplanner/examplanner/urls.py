from django.contrib import admin
from django.urls import path
from planner import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('add/', views.add_exam_view, name='add_exam'),
    path('edit/<int:exam_id>/', views.edit_exam_view, name='edit_exam'),
    path('delete/<int:exam_id>/', views.delete_exam_view, name='delete_exam'),
    path('logout/', views.logout_view, name='logout'),
]