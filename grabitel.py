age = int(input("Сколько вам лет "))
name = str(input("Ваше имя "))
mon5 = int(input("Сумма 5-ти рублёвых монет "))
mon10 = int(input("Сумма 10-ти рублёвых монет "))
c1 = int(input("1 число "))
c2 = int(input("2 число "))
c3 = int(input("3 число "))
c4 = int(input("4 число "))
c5 = int(input("5 число "))
c6 = int(input("6 число "))
c7 = int(input("7 число "))
c8 = int(input("8 число "))
c9 = int(input("9 число "))
a = 3
if(age % 3 == 0 and age > 40):
    print("Вы прошли проверку у 1-го охранника")
else:
    print("Вон отсюда")
if(name != "олег" and name != "Олег" and len(name) > 4):
    print("Вы прошли проверку у 2-го охранника")
else:
    print("Вон отсюда")
if(mon5 ** 2 + mon10 ** 2 > 500 or mon5 + mon10 % 7 == 0):
    print("Вы прошли проверку у 3-го охранника")
else:
    print("Вон отсюда")
if(c1 != 5 and c2 != 5 and c3 != 5 and c4 != 5 and c5 != 5 and c6 != 5 and c7 != 5 and c8 != 5 and c9 != 5 or c1 >= a and c2 >= a and c3 >= a and c4 >= a and c5 >= a and c6 >= a and c7 >= a and c8 >= a and c9 >= a):
    print("Семачег молодец")
else:
    print("HET")
