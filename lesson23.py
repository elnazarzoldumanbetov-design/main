#Множество - set, они уникальны(жалгыз)
#Обозначается с фигурной скобкой {}

# a = {1, 1, 1, 1, 22, 22, 3, 3, 3, 4, 5}
# print(a)


# thisset = {"apple", "banana", "cherry", "apple"}
# print(thisset)


# thisset = {"apple", "banana", "cherry", True, 1, 2}
# print(thisset)

# thisset = {"apple", "banana", "cherry", False, True, 0}
# print(thisset)


# thisset = {"apple", "banana", "cherry"}
# print(len(thisset))


# myset = {"apple", "banana", "cherry"}
# print(type(myset))



# thisset = {"apple", "banana", "cherry"}

# for x in thisset:
#   print(x)


# thisset = {"apple", "banana", "cherry"}

# print("banana" in thisset)


# thisset = {"apple", "banana", "cherry"}
# print("seg" not in thisset)



# thisset = {"apple", "banana", "cherry"}
# thisset.add("orange")
# print(thisset)


# thisset = {"apple", "banana", "cherry"}
# tropical = {"pineapple", "mango", "papaya"}

# thisset.update(tropical)
# print(thisset)



# thisset = {"apple", "banana", "cherry"}
# thisset.remove("banana")
# print(thisset)


# thisset = {"apple", "banana", "cherry"}
# thisset.pop()
# print(thisset)


# thisset = {"apple", "banana", "cherry"}
# thisset.clear()
# print(thisset)

# thisset = {"apple", "banana", "cherry"}
# del thisset
# print(thisset)


# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = set1.union(set2)
# print(set3)


# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = {"John", "Elena"}
# set4 = {"apple", "bananas", "cherry"}

# myset = set1.union(set2, set3, set4)
# print(myset)


# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple", "banana"}
# set3 = set1.intersection(set2)
# print(set3)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}
# set3 = set1.difference(set2)
# print(set3)

# x = frozenset({"apple", "banana", "cherry"})
# print(x)
# print(type(x))

# 1
# set = {10,20,30,40 }
# print(set)

# 2
# nums = [1, 2, 2, 3, 4, 4, 5]
# set = set(nums)
# print(set)

# 3
# s = {5, 8, 2, 9, 1, 7}
# print(len(s))

# 4
# s = {"apple", "banana", "orange"}
# print("banana" in s)
# print("grape" in s)

#5
# s = {10, 20, 30}
# s.add(40)
# s.remove(20)
# print(s)

# 6
# a = {1, 2, 3}
# b = {3, 4, 5}
# c = a.union(b)
# print(c)

#7
# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}
# c = a.intersection(b)
# print(c)

# 8
# a = {"python", "java", "go", "c++"}
# for r in a:S
#     print(r)

#9
# a = {4, 9, 1, 7, 3}
# r = 0
# for s in a:
#     r += s
# print(r)

#10
# s = {1, 2, 3, 4, 5, 6, 7, 8}
# for num in s:
#     if num % 2 == 0:
        # print(num)

#11
# s = {"red", "blue", "green", "yellow"}
# r = 0
# for a in s:
#     r += 1
#     print(r)
    


#12
# nums = [1, 2, 2, 3, 4, 4, 5, 5, 6]
# unique_set = set()
# for num in nums:
#     unique_set.add(num)
# print(unique_set)


#13
# a = {12,5,23,1,18}
# nums = 0
# for r in a:
#     if r > nums:
#         nums = r
#         print(nums)


#14
# a = {12,5,23,1,18}
# nums = 1
# for r in a:
#     if r >= nums:
#         nums = r
#         print(nums)

#15
# word = "banana"
# set = set(word)
# r = set.intersection()
# print(r)

# 16
# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7, 8}
# r = a.difference(b)
# print(r)

# 17
# a = {1, 2, 3}
# r = {1, 2, 3, 4, 5}
# if a.intersection(r):
#     print("True")
# else:
#     print("False")
#18
# nums = [10, 20, 10, 30, 20, 40, 50, 40]
# a = set(nums)
# print(a)
