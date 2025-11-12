#В модуле написать тесты для встроенных функций filter, map, sorted,
# а также для функций из библиотеки math: pi, sqrt, pow, hypot.
# Чем больше тестов на каждую функцию - тем лучше
import math
import pytest
from lesson6_function import area, sqrt_number, power_number, hypot_number, filter_numbers, make_map, make_sorted

def test_area():
    assert area(1) == math.pi #3.141592653589793
    #assert area(1) == math.pi+2

def test_sqrt_num():
    assert sqrt_number(25) == math.sqrt(25)
    #assert sqrt_num(25) == math.sqrt(16)

def test_power_number():
    assert power_number(2, 3) == pow(2, 3)
    #assert power_number(2, 3) == 2

def test_hypot_num():
    assert hypot_number(3, 4) == hypot_number(4, 3)
    #assert hypot_number(3, 4) == hypot_number(4, 4)

def test_filter_numbers():
    assert filter_numbers([4, 2, 6]) == [4, 2, 6]
    #assert filter_numbers([1, 2, 3]) == [1, 2, 3]

def test_make_map():
    # Список товаров
    product = [
        {"name": "Ноутбук", "price": 45000, "quantity": 2},  # 45000 * 2 = 90000
        {"name": "Смартфон", "price": 22000, "quantity": 5},  # 22000 * 5 = 110000
        {"name": "Наушники", "price": 8000, "quantity": 3},  # 8000 * 3 = 24000
    ]
    assert make_map(product) == [90000, 110000, 24000]
    #assert make_map(product) == [90000, 110000, 24001]

def test_make_sorted():
    product = ["keel", "ac/dc", "billy idol", "sinner"]
    assert make_sorted(product) == ["ac/dc", "billy idol", "keel", "sinner"]

#чистых функция в модуле my_bank.py нет