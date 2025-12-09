
park = {
    "Американские горки": {"цена": 500, "места": 5, "возраст": 12},
    "Колесо обозрение": {"цена": 300, "места": 8, "возраст": 0},
    "Комната страха": {"цена": 400, "места": 4, "возраст": 14},
    "Карусель": {"цена": 200, "места": 6, "возраст": 0},
}
def amusement_park(park):
    cart = []
    total = 0
    while True:
        age = int(input("Введите возрост"))
        name_park = input("Введите атракцион")
        if name_park not in park:
            print("Нет такого атракциона")
            continue
        if name_park[park]['Мест больше нет'] == 0:
            print("Вам пока нельзя на этот аттракцион")
            continue
        if name_park:
          amusement_park(park)