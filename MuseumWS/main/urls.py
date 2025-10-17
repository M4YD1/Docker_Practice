from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    
    # Экспонаты
    path('exhibits/', views.exhibit_list, name='exhibit_list'),
    path('exhibits/create/', views.exhibit_create, name='exhibit_create'),
    path('exhibits/<int:pk>/', views.exhibit_detail, name='exhibit_detail'),
    path('exhibits/<int:pk>/update/', views.exhibit_update, name='exhibit_update'),
    path('exhibits/<int:pk>/delete/', views.exhibit_delete, name='exhibit_delete'),
    
    # Фонды
    path('funds/', views.fund_list, name='fund_list'),
    path('funds/create/', views.fund_create, name='fund_create'),
    path('funds/<int:pk>/', views.fund_detail, name='fund_detail'),
    path('funds/<int:pk>/update/', views.fund_update, name='fund_update'),
    path('funds/<int:pk>/delete/', views.fund_delete, name='fund_delete'),
    
    # Выставки
    path('exhibitions/', views.exhibition_list, name='exhibition_list'),
    path('exhibitions/create/', views.exhibition_create, name='exhibition_create'),
    path('exhibitions/<int:pk>/update/', views.exhibition_update, name='exhibition_update'),
    path('exhibitions/<int:pk>/delete/', views.exhibition_delete, name='exhibition_delete'),
    
    # Реставрации
    path('restorations/create/', views.restoration_create, name='restoration_create'),
    
    # Перемещения
    path('movements/create/', views.movement_create, name='movement_create'),
    
    # Сотрудники
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/create/', views.employee_create, name='employee_create'),
    path('employees/<int:pk>/update/', views.employee_update, name='employee_update'),
    path('employees/<int:pk>/delete/', views.employee_delete, name='employee_delete'),
    
    # Профиль
    path('profile/update/', views.profile_update, name='profile_update'),
]