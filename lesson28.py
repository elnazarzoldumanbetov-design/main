# balance = 1000
# def show_balance():
#     print(f"Ваш баланс: {balance}")
# show_balance()
# def withdraw():
#     a = int(input("сколко снят?: "))
#     if a < balance:
#         r = balance - a
#         print(f"снято: {a} опший сумма {r}")
#     else:
#         print("недостаточно денги")
# # withdraw()
# def deposit():
#     a = int(input("сколко пополнить?: "))
#     r = balance + a
#     print(f"пополнено: {a} опший сумма {r}")
# # deposit()

# def r():
#     while True:
#         b = input("ведите что сделат: 1/2/3: ")
#         if b == 1:
#             print(show_balance())
#         elif b == 2:
#             print(withdraw())
#         elif  b == 3:
#             print(deposit())
#         else:
#             print("вы указывали не ту цифру")


# def bankomat():
#     while True:
#         a = int(input("Выберите функцию: "))

#         if a == 1:
#             b = show_balance(1000)
#             print(b)

#         elif a == 2:
#             c = withdraw()

#         elif a == 3:
#             j = deposit()

#         elif a == 4:
#             print("До свидания")
#             break

#         else:
#             print("Вы выбрали неправильную функцию, вы вернулись в главный меню")
#             break

# bankomat()

# def temperature():
#     print("градус 10")

# # temperature()

# def door_on():
#     print("Дверь открылась")

# door_on()

# def temperature(temp):
#     return temp

# def light_on(command):
#     return command

# def dooor_on(command):
#     return command


# def alice():
#     while True:
#         a = int(input("Выберите функцию:"))
#         if a == 1:
#             b = temperature(22)
#             print("Температура в доме:", b)
#         elif a == 2:
#             c = light_on("Cвет включен")
#             print(c)
#         elif a == 3:
#             h = light_on("Cвет отключен")
#             print(h)
#         elif a == 4:
#             d = dooor_on("Дверь открылся")
#             print(d)
#         else:
#             break
# alice()
