# dict - dictinary - словарь
# словарь стоит с ключа и значеним 
# json
# a = {
#     "name": "Ariet",
#     "age": 13,
#     "married": "False"
#     }
# print(a)
# print(a["name"])
# print(a.get["name"])
# print(a["age"])
# print(a["married"])
# print(len(a))
# print(type(a))


# thisdict = dict(name = "Ariet",age = 13,country = "Norway")
# print(thisdict)


# thisdict = {
#     'name': 'John', 
#     'age': 36, 
#     'country': 'Norway'
# }
# a = thisdict.keys()
# b = thisdict.values()
# print(a)
# print(b)


# thisdict = {
#     'name': 'John', 
#     'age': 36, 
#     'country': 'Norway'
# }

# thisdict.pop('country')
# thisdict.popitem()
# del thisdict
# thisdict.clear()
# a = thisdict.items()
# thisdict['married'] = True
# thisdict['type_sport'] = "football"
# thisdict['age'] = 20
# print(a)



#1
# thisdict = {
#     'name': "Ali",
#     'age': 16,
#     'grade': 10,
# }
# print(thisdict)

#2
# car = {
#     "brand": "Toyota",
#     "year": 2020,
#     "color": "white"
# }
# print(car["brand"])

#3
# car = {
#     "brand": "Toyota",
#     "year": 2020,
#     "color": "white"
# }
# car['price со'] = 20000
# print(car)

#4
# person = {
#     "name": "Aida",
#     "age": 18
# }
# person['age'] = 19
# print(person)

#5
# person = {
#     "name": "Aida",
#     "age": 18
# }
# person.pop('age')
# print(person)

#6
# user = {"login": "admin", "password": "1234"}
# print('email' in user)


#7
# products = {"apple": 50, "banana": 30, "orange": 40}
# print(len(products))

#8
# products = {
#     "apple": 50,
#     "banana": 30,
#     "orange": 40
# }
# a = products.keys()
# print(a)

#9
# products = {
#     "apple": 50,
#     "banana": 30,
#     "orange": 40
# }
# a = products.values()
# print(a)

#11
# prices = {"apple": 50, "banana": 30, "orange": 40}
# sum = sum(prices.values())
# print(sum)

#12
# prices = {"apple": 50, "banana": 30, "orange": 40}
# r = prices.values()
# print(max(r))

#13
# name = input("ведите имя: ")
# age = input("ведите возраст: ")
# r = {
#     "name": name,
#     "age": age
# }
# print(r)

#27
# numbers = {
#     "a": 10,
#     "b": 15,
#     "c": 20,
#     "d": 7
# }
# a = 0
# for r in numbers.values():
#     if r %2 == 0:
#         a += 1
# print(a)

#30
# prices = {
#     "apple": 50,
#     "banana": 30,
#     "orange": 80,
#     "pear": 40
# }
# max = 0 
# for x in prices.values():
#     if max > 1:
#         x +=1
#         print(max)


#29
# cores = {
#     "Ali": 85,
#     "Aida": 92,
#     "Nurlan": 70,
#     "Dana": 95
# }
# r = {}
# for name, cores in cores.items():
#     if cores > 80:
#         r[name] = cores
#         print(r)

#28
# students = {
#     "Ali": 17,
#     "Aida": 19,
#     "Nurlan": 18,
#     "Dana": 20
# }
# for r in students.values():
#     if r > 18:
#         print(r)


