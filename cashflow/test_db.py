# Импортируем модели
from core.models import Status, Type, Category, Subcategory, Transaction
from datetime import date

# --- 1. Статусы ---
status_business = Status.objects.create(name='Бизнес')
status_personal = Status.objects.create(name='Личное')
status_tax = Status.objects.create(name='Налог')
# Добавим ещё один для проверки расширяемости
status_other = Status.objects.create(name='Благотворительность')

# --- 2. Типы ---
type_income = Type.objects.create(name='Пополнение')
type_expense = Type.objects.create(name='Списание')

# --- 3. Категории и подкатегории ---
# Для типа "Списание"
cat_marketing = Category.objects.create(name='Маркетинг', type=type_expense)
sub_farpost = Subcategory.objects.create(name='Farpost', category=cat_marketing)
sub_avito = Subcategory.objects.create(name='Avito', category=cat_marketing)

cat_infrastructure = Category.objects.create(name='Инфраструктура', type=type_expense)
sub_vps = Subcategory.objects.create(name='VPS', category=cat_infrastructure)
sub_proxy = Subcategory.objects.create(name='Proxy', category=cat_infrastructure)

cat_office = Category.objects.create(name='Офисные расходы', type=type_expense)
sub_rent = Subcategory.objects.create(name='Аренда', category=cat_office)
sub_utilities = Subcategory.objects.create(name='Коммунальные', category=cat_office)

# Для типа "Пополнение"
cat_income = Category.objects.create(name='Доход', type=type_income)
sub_salary = Subcategory.objects.create(name='Зарплата', category=cat_income)
sub_invest = Subcategory.objects.create(name='Инвестиции', category=cat_income)

cat_other_income = Category.objects.create(name='Прочие поступления', type=type_income)
sub_gift = Subcategory.objects.create(name='Подарки', category=cat_other_income)

# --- 4. Транзакции (записи ДДС) ---
# Несколько примеров с разными датами, статусами и суммами
Transaction.objects.create(
    date=date(2026, 1, 15),
    status=status_business,
    type=type_expense,
    category=cat_marketing,
    subcategory=sub_farpost,
    amount=1500.00,
    comment='Размещение объявления на Farpost'
)

Transaction.objects.create(
    date=date(2026, 1, 20),
    status=status_business,
    type=type_expense,
    category=cat_infrastructure,
    subcategory=sub_vps,
    amount=3500.00,
    comment='Аренда VPS на месяц'
)

Transaction.objects.create(
    date=date(2026, 1, 25),
    status=status_personal,
    type=type_expense,
    category=cat_office,
    subcategory=sub_rent,
    amount=12000.00,
    comment='Оплата аренды офиса'
)

Transaction.objects.create(
    date=date(2026, 2, 1),
    status=status_business,
    type=type_income,
    category=cat_income,
    subcategory=sub_salary,
    amount=45000.00,
    comment='Заработная плата за январь'
)

Transaction.objects.create(
    date=date(2026, 2, 5),
    status=status_personal,
    type=type_income,
    category=cat_other_income,
    subcategory=sub_gift,
    amount=3000.00,
    comment='Денежный подарок'
)

Transaction.objects.create(
    date=date(2026, 2, 10),
    status=status_tax,
    type=type_expense,
    category=cat_marketing,
    subcategory=sub_avito,
    amount=750.00,
    comment='Продвижение на Avito'
)

Transaction.objects.create(
    date=date(2026, 2, 15),
    status=status_business,
    type=type_expense,
    category=cat_infrastructure,
    subcategory=sub_proxy,
    amount=1200.00,
    comment='Оплата прокси-серверов'
)

print("Тестовые данные успешно созданы.")