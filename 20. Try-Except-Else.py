try:
    a = 10
    b = 2
    result = a/b
except ZeroDivisionError:
    print("Error")
else:
    print("Result:", result)