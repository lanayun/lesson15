def plus(a,b):
    return a+b
def minuse(a,b):
    return a-b
def умножение(a,b):
    return a*b
def деление(a,b):
    return a /b
us = int(input("what do you want to do?1.+,2.-,3.*,4./:"))
num1 = int(input("please enter first number:"))
num2 = int(input("please enter second number:"))
if us == 1:
    print(plus(num1,num2))
elif us == 2:
    print(minuse(num1,num2))
elif us == 3:
    print(умножение(num1,num2))
elif us == 4:
    print(деление(num1,num2))
else:
    print("wrong number")