# Напишите программу "Школьный дневник"
# В дневнике хранятся предметы и оценки за них. Пользователь может:
from math import prod
from pprint import pp


usl = """
1. Посмотреть все предметы и оценки.
2. Добавить предмет.
3. Добавить оценку по предмету.
4. Посчитать среднюю оченку по предмету.
5. Посчитать обшую среднюю оценку по предмету.
6. Удалить предмет.
7. Выйти."""
students = {
    "Нурислам": {
        "Математика": [5, 4],
        "История": [3, 4],
},
"Арген": {
    "Физика": [4, 5],
    "Литература": [5]
} 
}
print(usl)
while True:
    req = input("Введите дейсвие: ")
    if req == '1':
        for name, predmets in students.items():
            print(name)
            for pred, bal in predmets.items():
                print(f"   {pred}:  {bal}")
    elif req == '2':
        name = input("Добавить ученика:")
        students[name] = {}
        print("Добавлен в наш список")
    elif req == '3':
        name = input("К какому ученику добавить предмет: ")
        predmet = input("Добавить предмет ученику: ")
        students[name][predmet] = []
        print("Успех")
    elif req == '4':
        name = input("К какому ученику добавить оценку: ")
        if name in students:
           predmet = input("Выбрать какому предмету: ")
           if predmet in students[name]:
               ball = int(input("Добавить оценку: "))
               students[name][predmet].append(ball)
               print("Успех")
        else:""