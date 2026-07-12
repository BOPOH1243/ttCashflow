from django import forms
from django.core.exceptions import ValidationError
from .models import Transaction, Status, Type, Category, Subcategory

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['date', 'status', 'type', 'category', 'subcategory', 'amount', 'comment']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'comment': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Если есть instance, подгружаем фильтры
        if self.instance.pk:
            # ограничиваем выбор категорий по текущему типу
            self.fields['category'].queryset = Category.objects.filter(type=self.instance.type)
            self.fields['subcategory'].queryset = Subcategory.objects.filter(category=self.instance.category)
        else:
            # по умолчанию пустые queryset (будут заполнены через JS)
            self.fields['category'].queryset = Category.objects.none()
            self.fields['subcategory'].queryset = Subcategory.objects.none()

        # Если передан POST и есть тип, можно предварительно фильтровать
        if self.data.get('type'):
            try:
                type_id = int(self.data.get('type'))
                self.fields['category'].queryset = Category.objects.filter(type_id=type_id)
            except (ValueError, TypeError):
                pass
        if self.data.get('category'):
            try:
                cat_id = int(self.data.get('category'))
                self.fields['subcategory'].queryset = Subcategory.objects.filter(category_id=cat_id)
            except (ValueError, TypeError):
                pass

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')
        subcategory = cleaned_data.get('subcategory')
        type_obj = cleaned_data.get('type')

        # Проверка: категория должна принадлежать выбранному типу
        if category and type_obj and category.type != type_obj:
            raise ValidationError("Выбранная категория не относится к указанному типу.")

        # Проверка: подкатегория должна принадлежать выбранной категории
        if subcategory and category and subcategory.category != category:
            raise ValidationError("Выбранная подкатегория не относится к указанной категории.")

        return cleaned_data

# Формы для справочников (аналогично)
class StatusForm(forms.ModelForm):
    class Meta:
        model = Status
        fields = ['name']

class TypeForm(forms.ModelForm):
    class Meta:
        model = Type
        fields = ['name']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'type']

class SubcategoryForm(forms.ModelForm):
    class Meta:
        model = Subcategory
        fields = ['name', 'category']