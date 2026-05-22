#  тема - циклы(for)(while)


# for новая переменная in массив
# # действие print()


# numbers = [1,5,10,20, True, "nurs"]
# for num in numbers:
#     print(num)


# y = [1 ,2 ,3 ,4 , 4, 4, 5, 6,7 ,7]
# for x in y:
#     print(x)

# numbers = [1, 2, 5, 8, 9, 11, 10, 20]
# for num in numbers:
#     if num % 2 != 0:
#         print(num)



# 🟡 ЗАДАЧА 1 — Вывести все числа
# numbers = [3, 7, 2, 9]
# for num in numbers:
#     print(num)


# 🟡 ЗАДАЧА 2 — Умножить числа
# numbers = [2, 4, 6, 8]
# for num in numbers:
#     print(num * 2)


# 🔵 ЗАДАЧА 3 — Только чётные числа
# numbers = [1, 2, 3, 4, 5, 6, 7]
# for num in numbers:
#     if num % 2 == 0:
#         print(num)


# break - токтотуу
# fruits = ["apple","banana","cherry","potato"]
# for x in fruits:
#     print(x)
#     if x == "cherry":
#         break
# continue - улантуу
# fruits = ["apple","banana","cherry","potato"]
# for x in fruits:
#     if x == "cherry":
#         continue
#     print(x)


# range - прямижуток
# for x in range(5):
#     print(x)

# for x in range(5):
#     print(x*5)


# for x in range(5, 100):
#     print(x)
#Если внутри range задать только одну цифру то выводится числы до него 
#Если внутри range задать 2 цифры Например 2 до 10 то выводится числа начиная с двух до 10(не включительно)
#Если задать три цифры то третя цифра отвечает за прямижуток между числами допустим задали 0, 20, 5 то вывод будет 0, 5, 15


# 1
# numbers = [5, 10, 15]

# total = sum(numbers)

# print(total)

# 2
# a = []
# words = ["кот", "программирование", "дом", "python"]

# for w in words:
#     if w >= len(0):
#         print(w)

# 3
# a = []
# weather = [2, 6, 7, 3, 8, 4, 9, 1, 5, 6]
# for w in weather:
#     if w > 5:
#         a.append(w)
# print(a)
# print(f"Погода свыше градуса 5, {len(a)} дня a = {a}")






