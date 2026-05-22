# numbers = [12, 5, 7, 30, 18, 25]
# max_number = numbers[1]
# for num in numbers:
#     if num > max_number:
#         max_number = num
#         print(max_number)

# подсказка
# numbers = [10, 5, 8, 17, 16, 20, 15]
# max1 = numbers[0]
# max2 = numbers[0]
# for num in numbers:
#     if num > max1:
#         max2 = max1
#         max1 = num
#     elif num > max2 and num != max1:
#         max2 = num
# print(max1)
# print(max2)



# numbers = [10, 5, 8, 20, 15]
# max1 = numbers[0]
# max2 = numbers[0]
# for num in numbers:
#     if num > max1:
#         max2 = max1
#         max1 = num
#     elif num > max2 and num != max1:
#         max2 = num
# print(max1)
# print(max2)

# numbers = [5, -3, 12, 7, -1, 20, -2, 10, -5, 15, 12, 532, -100]
# positive_numbers = []
# for num in numbers:
#     if num > 0:
#         positive_numbers.append(num)
#         print(positive_numbers)


# numbers = [1, 2, 2, 3, 4, 4, 5]
# unique_numbers = []
# for name in numbers:
#     if name not in unique_numbers :
#       unique_numbers.append(name)
# print(unique_numbers)




# balance = 1000
# operations = ["balance", "deposit", "withdraw", "withdraw", "balance"]
# for o in operations:
#     if o ==  "balance" :
#          print("Ваш баланс:" , balance)
#     elif o == "deposit":
#          balance += 500
#     elif o == "withdraw":
#          balance -= 300
# else:
#          print(balance)





# password = input(" ведите пароль: ")
# code = input("ведите код: ")
# if password == "":
#     print("Пароль пустой")
# elif len(password) < 8:
#     print("Слишком короткий пароль")
# elif code != "1234":
#     print("Код неверный")
# else:
#     print("Доступ разрешён")




# age = int(input("Жашыңды киргиз: "))
# student = input("Студенттик билет барбы? (trye/false): ")
# if age < 12:
#     print("Вход запрещён")
# elif 12 <= age <= 18 and student == "trye":
#     print("Скидка 50%")
# elif 12 <= age <= 18 and student == "false":
#     print("Скидка 20%")
# elif age > 18:
#     print("Обычная цена")



# 3. Интернет-магазин Условие
# summa = int(input("Введите сумму заказа: "))
# promo = input("Есть промокод? (да/нет): ")
# if summa < 500:
#     print("Минимальный заказ не выполнен")
# elif summa >= 5000 and promo == "да":
#     print("Скидка 15%")
# elif summa >= 5000 and promo == "нет":
#     print("Скидка 10%")
# elif 1000 <= summa <= 4999:
#     print("Скидка 5%")
# elif 500 <= summa < 1000:
#     print("Без скидки")



# 6. Доставка еды Условие
# summa = int(input("Введите сумму заказа: "))
# region = input("Введите район (центр/юг/север): ")
# if region not in ["центр", "юг", "север"]:
#     print("Доставка недоступна")
# elif summa >= 1500:
#     print("Бесплатная доставка")
# elif summa < 1500 and region == "центр":
#     print("Доставка 200 сом")
# elif summa < 1500 and (region == "юг" or region == "север"):
#     print("Доставка 300 сом")





# Регистрация пользователя Условие
# name = input("Введите имя: ")
# age = int(input("Введите возраст: "))
# email = input("Введите email: ")
# if name == "":
#     print("Имя пустое")
# elif age < 0:
#     print("Возраст некорректный")
# elif "@" not in email:
#     print("Email некорректный")
# else:
#     print("Регистрация успешна")


# Задание 1:
# дано переменное j = 17
# Выводите j до тех пор, пока j не станет 10. Когда j станет 10, остановите цикл.

# Задание 2:
# Напишите программу, которая выводит числа от 1 до 20, но останавливает цикл, если число равно 13.

# Задание 3:
# Напишите программу, которая выводит числа от 1 до 8, но пропускает число 5, используя while и continue.