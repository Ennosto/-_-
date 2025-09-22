"""Чтобы создать множество нужно в фигурных скобках перечислить элементы множества.
ВАЖНО:
Создать пустое множество нельзя при помощи фигурных скобок, нужно использовать функцию set()"""
# n = {}    # создается пустой словарь
# print(type(n))
# n_set = set()    # создается пустое множество
# print(type(n_set))
# numbers = {2, 4, 6, 8, 10}
# languages = {'Python', 'C#', 'C++', 'Java'}
# mammals = {'cat', 'dog', 'fox', 'elephant'}
#
# print(numbers)
# print(languages)
# print(mammals)
""" 
В функцию set() можно передать один аргумент. Передаваемый аргумент должен быть итерируемым объектом, 
таким как список, кортеж или строковое значение. Отдельные элементы объекта, передаваемого в качестве аргумента, 
становятся элементами множества:
"""
# myset1 = set(range(10))          # множество из элементов последовательности
# myset2 = set([1, 2, 3, 4, 5])    # множество из элементов списка
# myset3 = set('abcd')             # множество из элементов строки
# myset4 = set((10, 20, 30, 40))   # множество из элементов кортежа
# print(myset1)
# print(myset2)
# print(myset3)
# print(myset4)
"""Пустое множество также можно создать передав функции set() в качестве аргумента пустой список, строку или кортеж: """
# emptyset1 = set([])  # пустое множество из пустого списка
# emptyset2 = set('')  # пустое множество из пустой строки
# emptyset3 = set(())  # пустое множество из пустого кортежа
# print(emptyset1)
# print(emptyset2)
# print(emptyset3)
"""
Множества не могут содержать повторяющиеся элементы. 
Если в функцию set() передать аргумент, содержащий повторяющиеся элементы, 
то в множестве появится только один из этих повторяющихся элементов.
"""
my_list = [1, 2, 1, 2, 3, 8, 7, 6]
my_set = set(my_list)
my_list_1 = [2 * i for i in range(6)]

# print(my_list)
# print(my_set)

# myset1 = {1, 2, 3, 4}
# myset2 = set([1, 2, 2, 3, 3])
# myset3 = set('aaaaabbbbccccddd')
# my_set = my_set | myset1
# print(my_set)
# print(myset2)
# print(my_set)
# my_set.add(5)
# my_set.update(my_list_1)
# print(my_set)
# print(myset1)
# print(myset2)
# print(myset3)
# my_set4 = myset1 & myset3
# myset2.intersection(my_set)
# print(myset2 | my_set)
# print(my_set - myset2)
"""
Операции над множествами и методы:
"""
#Объединение
# Оператор | - работает только со множествами!
'Лучше применим метод union - принимает также в качестве параметра любой итерируемый объект:'
my_fruits = {"apple", "orange"}
your_fruits = {"orange", "banana", "pear"}

you_fruit_list = list(your_fruits)
our_fruits = set(my_fruits.union(you_fruit_list))

print(our_fruits)
"""
Добавление элементов в множество
"""

colors = {"red", "green", "blue"}

# Метод add добаляет новый элемент в множество
colors.add("purple")
# Добавление элемента, который уже есть в множестве, не изменяет
# это множество
colors.add("red")
print(colors)

# Метод update принимает iterable-объект (список, словарь, генератор и т.п.)
# и добавляет все элементы в множество
numbers = {1, 2, 3}
numbers.update(i**2 for i in [1, 2, 3])
print(numbers)
