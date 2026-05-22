# множествынные аргументы
# def add(*args)

# def add(*args):
#     for number in args:
#         print(number)

# add(1,2,3,4,5,6,7,8)


#1
# def calculator(*args):
#     for a in args:
#         print(a * a)
# calculator(2,5,10,20)


# 2
# def buy_fruit(*args):
#     for r in args:
#         print(r)
# buy_fruit("banana","mango","apple")

#3
# def str(*args):
#     for a in args:
#         print(a)
# str("banana","mango","apple","chery")

#Ключевые аргументы
# **kwargs - keywoards arguments
#он работает с dictinary


# def introduce(**kwargs):
#     for key, values in kwargs.items():
#         print(key, values)

# introduce(name="Ariet", age=13)

# def introduce(**kwargs):
#     for key in kwargs:
#         print(key)

# introduce(name="Sanjarbek", age=20)

#1
# def sum_all(*args):
#     print(sum(args))

# sum_all(1,2,3,4,5)

#2
# def max_value(*args):
#     print(max(args))

# max_value(5,10,15,20)

#3
# def print_args(*args):
#     print(*args)

# print_args(1,2,3,4,5,6,7,8,9)


#4
# def print_user(**kwargs):
#     for key, values in kwargs.items():
#         print(key, values)

# print_user(game = "free fire")

#5
# def print_user(**kwargs):
#     for key, values in kwargs.items():
#         print(key, values)

# print_user(name="Ariet", age=13)

#6
# def product(*args):
#         for a in args:
#             print(a * a)
# product(2,5,10,20)



