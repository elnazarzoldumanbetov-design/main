#1
# def grade(score):
#     if score == 5:
#         print("Отлично")
#     elif score == 4:
#         print("Хорошо")
#     elif score == 3:
#         print("Не плохо")
#     else:
#         print("Плохо")
# grade(5)
# grade(4)
# grade(3)
# grade(2)

#2
# def  compare(a, b):
#     if a > b :
#         print(f"большее число: {a} ")
#     else:
#         print(f"большее число: {b} ")
# compare(13,12)
# compare(100,935)


#3
# def  password_check(password):
#     if len(password) > 8:
#         print("Good password")
#     else:
#         print("short password")
# password_check("123456789")
# password_check("12345")


# def temperature_check(temp):
#     if temp > 0 :
#         print("Тепло")
#     else:
#         print("Холодно")

# temperature_check(5)
# temperature_check(-10)


# def  number_type(n):
#     if n % 2 == 0:
#         print("Четное")
#     else:
#         print("Нечетное")

# number_type(12)
# number_type(13)

# def discount(price):
#     print(price - (price * 10)/100)

# discount(500)

# 1
# def sum_list(numbers):
#     print(sum(numbers))

# nums = [3, 7, 2, 9, 1]
# sum_list(nums)  
# 2
# def max_list(numbers):
#     print(max(numbers))

# nums = [32, 5, 2, 17, 1]
# max_list(nums)  
# 3
# def min_list(numbers):
#     print(min(numbers))

# nums = [13, 1, 4, 6, 10]
# min_list(nums)  


# def guess_number():
#     number = 0
#     while number != 7:
#         number = int(input("Угадай число: "))

#         if number == 7:
#             print("Правильно!")
#         else:
#             print("Неправильно, попробуй ещё")

# guess_number()


# def  multiply(num):
#     for r in range(1, 11):
#         print(num, "x", r, "=", num * r)       
# multiply()


# 1
# balance = 2012
# def show_balance():
#     print(f"Ваш баланс: {balance}")

# show_balance()


#2
# def withdraw():
#     balance = 1000
#     a = int(input("сколко снят?: "))
#     if a <+ balance:
#         r = balance - a
#         print("снято ", a ,"осталос", r)
#     else:
#         print("недостаточно денги")
# withdraw()

#3
# balance = 2012
# def deposit():
#     a = int(input("сколко пополнить?: "))
#     r = balance + a
#     print(f"пополнено: {a} опший сумма {r}")

# deposit()




# balance = 2012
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
# withdraw()
# def deposit():
#     a = int(input("сколко пополнить?: "))
#     r = balance + a
#     print(f"пополнено: {a} опший сумма {r}")
# deposit()

# def r():
#     "while"
#     b = input("ведите что сделат: 1/2/3: ")
#     if b == 1:
#         print(show_balance())
#     elif b == 2:
#         print(withdraw())
#     elif  b == 3:
#         print(deposit())
#     else:
#         print("вы указывали не ту цифру")

