# def average(*args):
#     return sum(args) / len(args)
# print(average(5,10,15) )


# def find_min(*args):
#     a = args[1]
#     for arg in args:
#         if arg < a:
#             arg = a
#     print(a)
# find_min(5,2,9,1)

# def profile(**kwargs):
#     for key,velue in kwargs.items():
#         print(key,velue)

# profile(name="Ariet", age=13)   
            # d/z
# def  longest_value(**kwargs):
#     for velues in kwargs:
#         print(len(max(velues)))

# longest_value(name="Ali", city="Bishkek", job="Developer")
# def all_even(*args):
#     for a in args:
#         if a % 2:
#             print("True")
#         else:
#             print("False")
# all_even(2, 4, 6)
# all_even(2, 3, 6) 


# def sum_big(*args):
#     for suma in args:
#         if suma > 10:
#             print(sum(suma))

# sum_big(5, 12, 3, 20)

#3
# def max_key(**kwargs):
#     for key,velue in kwargs.items():
#         print(max(velue))

# max_key(a=10, b=25, c=7)  


#4
def add_prefix(**kwargs):
    a = {}
    for key, velue in kwargs.items():
        a["user_" + key]
    print(a)

add_prefix(name="Ariet", age=13)
