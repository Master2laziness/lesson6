import math

def area(radius):
    area = math.pi * radius**2
    return area

def sqrt_number(num):
    sqrt = math.sqrt(num)
    return sqrt

def power_number(base, exp):
    power = base**exp
    return power

def hypot_number(x, y):
    #гипотенуза
    result = math.hypot(x, y)
    return result

def is_even(x):
   # Чётное число делится на 2 без остатка, нечётное нет
   return x % 2 == 0

def filter_numbers(elements):
    # исходный список
    #elements = [1, 2, 3, 4, 5, 6]
    # создаём объект filter, применяя функцию к списку
    built = filter(is_even, elements)
    # выводим на экран тип объекта built
    return(list(built))

#print(filter_numbers([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]))

# Определяем функцию для вычисления стоимости товаров одного вида
def calculate_total(product):
    return product['price'] * product['quantity']

def make_map(product):
    # Применяем map() с функцией calculate_total ко всем товарам
    totals = map(calculate_total, product)
    return list(totals)
    #print(list(totals))  # [90000, 110000, 24000] — общая стоимость всех товаров одного типа

def make_sorted(list_data):
    return list(sorted(list_data))