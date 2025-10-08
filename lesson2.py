mat = 42 # минимальное 30
rus = 52 # минимальное 40
inf = 95 # минимальное 100

if(mat >=30 and rus >= 40 or inf == 100):
    print("Ты поступил")
else:
    print("Ты завалил")

print(((2+2)/(4*(3**2)))+5)

x = 1
print(((2*(1/x))/(x**(2-x)))+(1/4))

age = int(input("Введите ваш возраст "))
name = str(input("Введите ваше имя "))
rub5 = int(input("Какова сумма ваших 5 рублёвых монет "))
rub10 = int(input("Какова сумма ваших 10 рублёвых монет "))
if(age > 21 and age % 2 == 0 and name != "Олег" and name != "олег" and rub5 >=20 or rub10 >=20 and rub5 + rub10 >= 20 and rub5 + rub10 / 20):
    print((rub5 + rub10) / 20)
    print("Вы можете купить столько хот догов")
else:
    print("Тебе низя хот дог")
