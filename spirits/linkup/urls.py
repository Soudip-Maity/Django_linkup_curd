from . import views
from django.urls import path


urlpatterns = [
  path('', views.linklist, name="linklist"),
  path('create/', views.link_create, name="link_create"),
  path('<int:link_id>/edit/', views.link_edit, name="link_edit"),
  path('<int:link_id>/delete/', views.link_delete, name="link_delete"),
  path('register/', views.register, name="register"),
  path('<int:user_id>/profile/', views.user_info, name="user_info"),

] 