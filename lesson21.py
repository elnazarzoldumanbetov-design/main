# тема - цикл while
# Тема - цикл While
# Цикл While - это цикл, который выполняется, пока условие истинно(True).
#Можно сказать что этот цикл безконечный, так как он будет выполняться до тех пор пока условие не станет ложным(False).
#Синткасис цикла While:
# while условие:
#     тело цикла
#     (код который будет выполняться, пока условие истинно)


# пример 1
# i = 1
# while i <= 100:
#     print(i)
#     if i == 40:
#         break
# i += 1

# пример 2
# i = 1
# while i <= 10:
#     i += 1
#     if i == 4:
#         continue
#     print(i)



# j = 1
# while j < 17:
#     print(j)
#     if j == 10:
#         break
#     j += 1


# j = 1
# while j < 20:
#     j += 1
#     if j == 13:
#         continue
#     print(j)



# j = 1
# while j < 8:
#     j += 1
#     if j == 5:
#         continue
#     print(j)



# j = 1
# while j <= 10:
#     if j % 3 == 0:
#         continue
#     print(j)
# j += 1



# while True:
#     password = input("Введите пароль: ")
#     if password == "python123":
#         print("Доступ разрешен")
#         break
#     else:
#         print("Неверный пароль")




# i = 1
# while i <= 50:
#     if i % 3 == 0:
#         i += 1
#         continue
#     elif i % 11 == 0:
#         break
#     else:
#         print(i)
#     i += 1

# i = 1
# while i <= 12:
#     i += 1
#     if i == 4:
#         continue
#     elif i == 9:
#         continue
#     print(i)


# i = 1
# while i <= 100:
#     if i % 7 == 0:
#         continue
#         print(i)
#     i += 1





# while True:
#     i = int(input("Введите число: "))
#     if i == 0:
#         print("Программа остановлена")
#         break




# i = 1
# while i <= 50:
#     if i % 5 == 0 and i % 3 == 0:
#         break
#     print(i)
#     i += 1


# a = []
# b = []
# while True:
#     i = int(input("Введите число: "))
#     if i < 0:
#         b.append(i)
#         continue
#     elif i == 0:
#         break
#     else:
#         a.append(i)
#         print(i)
# print(a)
# print(b)








# i = 1
# while i <= 100:
#     if i % 2 == 0:
#         i += 1
#         continue
#     elif i > 35 and i % 5 == 0:
#         break
#     print(i)
#     i += 1


# i = 1
# while i <= 100:
#     if i % 2 == 0 and i % 3 == 0:
#         i += 1
#         continue
#     elif i > 50 and i % 7 == 0:
#         break
#     print(i)
#     i += 1


