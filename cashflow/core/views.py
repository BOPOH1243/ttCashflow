from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Transaction, Status, Type, Category, Subcategory
from .forms import TransactionForm, StatusForm, TypeForm, CategoryForm, SubcategoryForm
from django.http import JsonResponse
from .models import Category, Subcategory
# ---- Транзакции ----
def transaction_list(request):
    queryset = Transaction.objects.select_related('status', 'type', 'category', 'subcategory').all()

    # Фильтрация
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    status = request.GET.get('status')
    type_filter = request.GET.get('type')
    category = request.GET.get('category')
    subcategory = request.GET.get('subcategory')

    if date_from:
        queryset = queryset.filter(date__gte=date_from)
    if date_to:
        queryset = queryset.filter(date__lte=date_to)
    if status:
        queryset = queryset.filter(status_id=status)
    if type_filter:
        queryset = queryset.filter(type_id=type_filter)
    if category:
        queryset = queryset.filter(category_id=category)
    if subcategory:
        queryset = queryset.filter(subcategory_id=subcategory)

    # Для фильтров в шаблоне
    statuses = Status.objects.all()
    types = Type.objects.all()
    categories = Category.objects.all()
    subcategories = Subcategory.objects.all()

    context = {
        'transactions': queryset.order_by('-date'),
        'statuses': statuses,
        'types': types,
        'categories': categories,
        'subcategories': subcategories,
        'filters': request.GET,
    }
    return render(request, 'core/transaction_list.html', context)

def transaction_create(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись создана.')
            return redirect('core:transaction_list')
    else:
        form = TransactionForm()
    return render(request, 'core/transaction_form.html', {'form': form, 'title': 'Создание записи'})

def transaction_update(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись обновлена.')
            return redirect('core:transaction_list')
    else:
        form = TransactionForm(instance=transaction)
    return render(request, 'core/transaction_form.html', {'form': form, 'title': 'Редактирование записи'})

def transaction_delete(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        transaction.delete()
        messages.success(request, 'Запись удалена.')
        return redirect('core:transaction_list')
    return render(request, 'core/transaction_confirm_delete.html', {'transaction': transaction})

# ---- Справочники ----
def reference_list(request):
    statuses = Status.objects.all()
    types = Type.objects.all()
    categories = Category.objects.select_related('type').all()
    subcategories = Subcategory.objects.select_related('category').all()
    return render(request, 'core/reference_list.html', {
        'statuses': statuses,
        'types': types,
        'categories': categories,
        'subcategories': subcategories,
    })

# Обобщённые функции для CRUD справочников (можно реализовать через классы, но для простоты оставим функции)
def reference_create(request, model, form_class, template_name='core/reference_form.html', redirect_url='core:reference_list'):
    if request.method == 'POST':
        form = form_class(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Элемент добавлен.')
            return redirect(redirect_url)
    else:
        form = form_class()
    return render(request, template_name, {'form': form, 'title': f'Добавление {model._meta.verbose_name}'})

def reference_update(request, pk, model, form_class, template_name='core/reference_form.html', redirect_url='core:reference_list'):
    instance = get_object_or_404(model, pk=pk)
    if request.method == 'POST':
        form = form_class(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Элемент обновлён.')
            return redirect(redirect_url)
    else:
        form = form_class(instance=instance)
    return render(request, template_name, {'form': form, 'title': f'Редактирование {model._meta.verbose_name}'})

def reference_delete(request, pk, model, redirect_url='core:reference_list'):
    instance = get_object_or_404(model, pk=pk)
    if request.method == 'POST':
        instance.delete()
        messages.success(request, 'Элемент удалён.')
        return redirect(redirect_url)
    return render(request, 'core/reference_confirm_delete.html', {'object': instance})



def api_categories(request):
    type_id = request.GET.get('type')
    if type_id:
        categories = Category.objects.filter(type_id=type_id).values('id', 'name')
    else:
        categories = Category.objects.all().values('id', 'name')
    return JsonResponse(list(categories), safe=False)

def api_subcategories(request):
    category_id = request.GET.get('category')
    if category_id:
        subcats = Subcategory.objects.filter(category_id=category_id).values('id', 'name')
    else:
        subcats = Subcategory.objects.all().values('id', 'name')
    return JsonResponse(list(subcats), safe=False)