#Инкапсуляция - скрытые и защита
#   public - публичный
#   _protected - защищенный
#   __private - приватный
# Наследование




class Animal: # Родительский класс
    def __init__(self, name, age, color, gender):
        self.name = name # атрибуты класса 
        self.age = age
        self.color = color
        self.gender = gender

    # декораторы
    @property
    def age(self):
        return self.__age 
    
    @age.setter
    def age(self, newage):
        if newage >0 and newage <20:
            self.__age = newage

    def set_name(self, new_name): # методы класса
        self.name = new_name

    def info(self):
        print(f"{self.name} Возраст: {self.age} Цвет: {self.color} Пол: {self.gender}")

class Cat(Animal):
    def mau(self):
        print("мяу-мяу")

class Dog(Animal):
    def gav(self):
        print("gav-gav")
# 1) создать метод info() который выводит информацию
# 2) добавить атрибуты т.к. color, gender
# 3) создать метод set_name() который изменяет имя
cat1=Cat('Felix', 2)
вщп1=Dog('Bobik', 3)

    
# Магазин с наследованием
# Базовый класс Product
# Общие атрибуты для всех товаров:
# name - название товара
# price - цена
# quantity - количуство товара на складе
# Методы:
# buy (amount) - уменьшает количество товара при покупке, если хватает на складе.
# show_info() - выводит информацию о товаре

class Product:
    def __init__(self, name, price, quantity, expiration_date):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.expiration_date = expiration_date
    def buy(self, amount):
        if amount > self.quantity:
            print(f"Недостаточно товара на складе {self.name}")
            return
        self.quantity -= amount
        print(f"Покупка {amount} шт. {self.name} успешно")

    def show_info(self):
        print(f"Название{self.name} Цена:{self.price} Кол-во {self.quantity}")

class FoodProduct(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)(self, name, price, quantity)
        super().__init__(name, price, quantity)
        self.quantity= quantity

    def show_expiration(self):
        print(f"Товар: {self.name}, срок годности до{self.expiration_date}")

class ElectronicsProduct(Product):
    def __init__(self, name, price, quantity, warranty_years):
        super().__init__(name, price, quantity)
        self.warranty_years = warranty_years

    def show_warranty(self):
        print(f"Товар: {self.name}, гарантия до {self.warranty_years} года")

bread = FoodProduct('Хлеб, 25')

class ElectronicsProduct(Product):

   

# Класс FoodProduct (наследник Product)
# Доп. атрибут: expiration_date - строк годности
# Доп. метод: show_expiration - вывод строк годности товара