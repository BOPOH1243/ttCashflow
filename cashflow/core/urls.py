from django.urls import path
from . import views
from .models import Status, Type, Category, Subcategory

app_name = 'core'

urlpatterns = [
    # Транзакции
    path('', views.transaction_list, name='transaction_list'),
    path('create/', views.transaction_create, name='transaction_create'),
    path('update/<int:pk>/', views.transaction_update, name='transaction_update'),
    path('delete/<int:pk>/', views.transaction_delete, name='transaction_delete'),

    # Справочники
    path('references/', views.reference_list, name='reference_list'),

    # Статусы
    path('status/create/', views.reference_create, {'model': Status, 'form_class': views.StatusForm}, name='status_create'),
    path('status/update/<int:pk>/', views.reference_update, {'model': Status, 'form_class': views.StatusForm}, name='status_update'),
    path('status/delete/<int:pk>/', views.reference_delete, {'model': Status}, name='status_delete'),

    # Типы
    path('type/create/', views.reference_create, {'model': Type, 'form_class': views.TypeForm}, name='type_create'),
    path('type/update/<int:pk>/', views.reference_update, {'model': Type, 'form_class': views.TypeForm}, name='type_update'),
    path('type/delete/<int:pk>/', views.reference_delete, {'model': Type}, name='type_delete'),

    # Категории
    path('category/create/', views.reference_create, {'model': Category, 'form_class': views.CategoryForm}, name='category_create'),
    path('category/update/<int:pk>/', views.reference_update, {'model': Category, 'form_class': views.CategoryForm}, name='category_update'),
    path('category/delete/<int:pk>/', views.reference_delete, {'model': Category}, name='category_delete'),

    # Подкатегории
    path('subcategory/create/', views.reference_create, {'model': Subcategory, 'form_class': views.SubcategoryForm}, name='subcategory_create'),
    path('subcategory/update/<int:pk>/', views.reference_update, {'model': Subcategory, 'form_class': views.SubcategoryForm}, name='subcategory_update'),
    path('subcategory/delete/<int:pk>/', views.reference_delete, {'model': Subcategory}, name='subcategory_delete'),
    path('api/categories/', views.api_categories, name='api_categories'),
    path('api/subcategories/', views.api_subcategories, name='api_subcategories'),
]