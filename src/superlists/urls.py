from django.urls import path
from lists import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('lists/new', views.new_list, name='new_list'), # หรือ 'lists/new/' ตามที่เทสคุณเขียนไว้
    path('lists/<int:list_id>/', views.view_list, name='view_list'),
    # ลบบรรทัดที่ซ้ำออกไปเลยครับ
]