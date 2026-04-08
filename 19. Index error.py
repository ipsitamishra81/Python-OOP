my_list = [1, 2, 3]
list1 = [1, 2, 3]

lst = [1, 2, 3]

try:
    print(lst[5])
except IndexError:
    print("Index out of range")