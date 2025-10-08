length1 = 5
width1 = 3
area1 = length1 * width1
print(f"Площадь комнаты: {area1}")

length2 = 7
width2 = 4
area2 = length2 * width2
print(f"Площадь комнаты: {area2}")

def ploshad(length, width):
    area = length * width
    return area

area1 = ploshad(5, 3)
print(f"Площадь посчитанная через ф-цию: {area1}")

def is_Adult(age):
    if age >= 18:
        return True
    else:
        return False
    
if is_Adult(20):
    print("Доступ разрешён")
else:
    print("Катись отсюда малой")

p = 3.14
def circle_radius(radius):
    area = (radius ** 2) * p
    return area
area40 = circle_radius(4)
print(f"площадь {area40}")


def max_of_three(a, b, c):
    if a > b > c:
        return a
    if a < b > c:
        return b
    else:
        return c
max = max_of_three(23,121,4234)
print(f"наибольшее {max}")
