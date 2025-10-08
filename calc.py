num1 = int(input("Введите 1 число: "))
num2 = int(input("Введите 2 число: "))

# + - * / %
char = str(input("Введите знак + - * / %: "))

if(char == "+"):
    print(num1 + num2)
elif(char == "-"):
    print(num1 - num2)
elif(char == "*"):
    print(num1 * num2)
elif(char == "%"):
    print(num1 % num2)
elif(char == "/"):
    print(num1 / num2)
else:
    print("Ты препутал")
    