# admin.py
from django.contrib import admin
from .models import Status, Type, Category, Subcategory, Transaction

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'type')
    list_filter = ('type',)
    search_fields = ('name',)
    ordering = ('type', 'name')

@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)
    ordering = ('category', 'name')

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    # Поля, отображаемые в списке
    list_display = ('id', 'date', 'status', 'type', 'category', 'subcategory', 'amount', 'created_at', 'comment')
    
    # Фильтры в правой боковой панели
    list_filter = ('status', 'type', 'category', 'subcategory', 'date', 'created_at')
    
    # Поля для поиска
    search_fields = ('comment', 'amount')
    
    # Сортировка по умолчанию (по дате, новые сверху)
    ordering = ('-date', '-created_at')
    
    # Автоматически заполняемые поля (только для чтения)
    readonly_fields = ('created_at', 'updated_at')
    
    # Поля, которые можно редактировать прямо в списке
    list_editable = ('status', 'category', 'subcategory', 'amount', 'comment')
    
    # Группировка полей на странице редактирования
    fieldsets = (
        ('Основная информация', {
            'fields': ('date', 'status', 'type', 'category', 'subcategory')
        }),
        ('Финансовые данные', {
            'fields': ('amount', 'comment')
        }),
        ('Системные данные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)  # Сворачиваемая секция
        }),
    )
    
    # Фильтр по дате с удобным интерфейсом
    date_hierarchy = 'date'
    
    # Действия, доступные для нескольких записей
    actions = ['make_income', 'make_expense']
    
    def make_income(self, request, queryset):
        # Пример кастомного действия
        # Здесь можно реализовать логику массового обновления
        pass
    make_income.short_description = "Отметить как доход"
    
    def make_expense(self, request, queryset):
        # Пример кастомного действия
        pass
    make_expense.short_description = "Отметить как расход"