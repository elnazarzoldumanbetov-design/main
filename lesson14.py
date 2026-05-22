# №1
# num = int(input("ведите число:"))
# if num % 2 == 0: 
#     print("Чётное")
# else:
#     print("Нечётное")

# №2
# login = input("ведите логин")
# if login == "":
#     print("логин пустой")
# elif len(login) < 5:
#     print("Короткий логин")
# else: 
#     print("Логин принят")

# №3
# hour = int(input("ведите возраст :"))
# if hour >= 22 or hour <= 5:
#     print("ночь")
# elif hour >= 6 and hour <= 11:
#     print("утро")
# elif hour >= 12 and hour <= 17:
#     print("день")
# else:
#     print("вечер")

# №4
# a = float(input("ведите сумму покупки:"))
# if a >= 5000:
#     print(a - (20 / 100 * a))
# elif a >= 2000:
#     print(a - (10 / 100 * a)) 
# else:
#     print("скидки нет,итоговая цена",a)  


# №5
# age = int(input("ведите возраст:"))
# passport = input("есть ли пасспорт?(да/ нет):")
# if age >= 18 and passport == "да":
#     print("доступ разрешен")
# else:
#     print("Доступ запрещён")


# №6
# password = input("Введите пароль: ").strip()

# if password == "" or password.strip() == "":
#     print("Пароль пустой")

# elif len(password) < 8:
#     print("Слишком короткий")

# elif not password.isdigit():
#     print("Нужна хотя бы 1 цифра")

# else:
#     print(f"Пароль принят, ваш пароль {password}")


# login = input("ведите логин: ").strip
# if login == "":
#     print("Логин слишком короткий")
# elif len(login) < 5:
#     print(f"Логин слишком короткий {login}")
# elif login.isspace():
#     print("Логин не должен содержать пробелы")
# else:
#     print(f"логин принят {login} длина: {len(login)}")

# подсказка:
# a = input("спросите сумму покупки")
# if type(a) != int:
#     print("сумма покупки должень быт интежер")
# else: 
#     print(b = int(a))


# №8
# a = input("спроси Сумма покупки: ")
# if a == "":
#     print("сумма покубки не может быт пустой")
# elif type(a) != int:
#     print("сумма покупки должен быть интежер ")
# elif type(a) == str:
#     print(f"сумма покупки: {type(int(a))}")
# elif int(a) >= 5000:
#     print("скидка 20%")
# elif int(a) >= 2000 and int(a) < 4999:
#     print("скидка 10%")
# else:
#     print("скидки нет",a)