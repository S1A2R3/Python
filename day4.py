# # a = input("Enter a number: ")
# # b = input("Enter another number: ")

# # print(int(a) + int(b))

# # a = 12
# # print(type(a))

# # a = "12"
# # print(str(a))


# a = [1, 2, 3, 4, 5]

# print(type(a))

# data = ["hello", 1, True, 1.5]
# print(data)

# print(data[0])

# print(a[-1])

# print(len(data))

# teachers = ["Nasir", "Ram", "Hari", "Gita", "Sita", "Amir", "Arif", "Jhon"]
# print(teachers[1:5])
# print(teachers[1:])
# print(teachers[:5])
# print(teachers[:])


a = [1, 2, 3, 4, 5]
a.remove(4)
print(a)

# clear delete everything from the list
teachers = ["Nasir", "Ram", "Hari", "Gita", "Sita", "Amir", "Arif", "Jhon"]
teachers.clear()
print(teachers)

# del
data = [1, 2, 3, 4, 5]
del data[0]

print(data)

# pop
remove_data = data.pop()
print(data)
print(remove_data)

print(teachers.count("Ram"))
print(data.index(3))

data.sort(reverse=False)
print(data)

data.reverse()
print(data)


a = [1, 2, 3, 4, 5, 6]
b = [5, 6, 7, 8, 9, [10, 11, 12, 15]]
print(a + b)


print(b[5][1])
