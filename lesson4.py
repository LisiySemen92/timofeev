file = open("test.txt", "r", encoding="utf-8")
content = file.read() # Чтение (вывод) файлов 
file.close() # Важно закрыть файл после чтения

print(content)

# С конструкцией with файл автоматически закроется после последней команды в width
with open("test.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)

# "r" - чтение read (по умолчанию)
# "w" - запись write (перезаписывает файл)
# "a" - добавляет в конец файла append
# "r+" - чтение и запись

# Режим "w" - перезапись (если файл не существует, то будет создан, если существует - перезапишится)
with open("output.txt", "w", encoding="utf-8") as file:
    # \n - отступ на следующую строку (Enter)
    # write() - метод записи в файл
    file.write("Привет, это мой первый записанный файл через пайтон \n")
    file.write("А это вторая, йоу \n")

# Режим "a" - добавляет строку в конец файла, после остальных записей (никогда их не заменит)
with open("output.txt", "a", encoding="utf-8") as file:
    file.write("А это строка добавлена в конце, позже (честно)")

# МЕТОДЫ ЧТЕНИЯ ФАЙЛОВ

with open("output.txt", "r", encoding="utf-8") as file:
    # read() - читает и выводит файл как одну строку
    content = file.read()
    print("Весь файл: ")
    print(content)

with open("output.txt", "r", encoding="utf-8") as file:
    #readline() - читает только одну строку каждый вызов
    line1 = file.readline()
    line2 = file.readline()
    print("Первая строка: ", line1)
    print("Вторая строка: ", line2)

with open("output.txt", "r", encoding="utf-8") as file:
    #readlines() - читает все строки и заносит их в список
    lines = file.readlines()
    print("Все наши строки как список: ")
    for line in lines:
        print(line.strip()) #strip() - убирает лишнике пробелы и переносы строк

with open("numbers.txt", "w", encoding="utf-8") as file:
    file.write("1 \n")
    file.write("2 \n")
    file.write("3 \n")
    file.write("4 \n")
    file.write("5 \n")
    file.write("6 \n")
    file.write("7 \n")
    file.write("8 \n")
    file.write("9 \n")
    file.write("10 \n")


with open("numbers.txt", "r", encoding="utf-8") as file:
    numbers_file = file.readlines()

print(numbers_file)
temp = 0

with open("numbers.txt", "r", encoding="utf-8") as file:
    for i in numbers_file:
        temp = temp +int(i.strip())
        print(i.strip())
    print("Сумма: ", temp)
