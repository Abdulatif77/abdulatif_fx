class Transport:
    def __init__(self, speed, capacity):
        self._speed = speed # текущая скорость (км/ч)
        self._capacity = capacity # вместимость (кол-во)

    def start(self): # сообщение, что транспорт начал движение
        print("Трансаорт только начал движение")

    def stop(self):
        print("Транспорт остановил движение")
    def info(self): # строку с основной инфо о транспорте.
        print(f"Скорость {self._speed} км/ч, вместимость {self._capacity}чел")

class Car(Transport):
    def __init__(self, speed, capacity, brand):
        super().__init__(speed, capacity)
        self.brand = brand # марка автомобиля.

    def info(self):
        base_info = super().info()
        print(f"Автомобиль {self.brand}: {base_info}")

class Bus(Transport):
    def __init__(self, speed, capacity, route_number):
        super().__init__(speed, capacity)
        self.route_number = route_number # номер маршрута

    def info(self):
        base_info = super().info()
        print(f"Автобус {self.route_number}: {base_info}")

# Класс Electric:
# Имеет атрибут: _battery_level - уровень заряда батареи (%)
# Методы: charge() - заряжает батарею до 100%.
# battery_status() - показывает уровень заряда.
# Класс ElectricCar - пример множественного наследования:
# Наследуется от Car и Electric.
# Переопределяет метод info(), долбавляя данные о заряде батареи.

# class Electric:
#     def __init__(self, battery_level):
#         self._battery_level = battery_level # уровень заряда батареи (%)
    
#     def 


class ElectricCar(Car, Electric):
    def __init__(self, speed, capacity, brand, battery_level):
        Car.__init__(self, speed, capacity, brand)
        Electric.__init__(self, battery_level)

    def info(self):
        car_info = Car.info(self)
        return f"Электромобиль {self.brand}. {car_info}. Заряд: {self._battery_level}%"
    

tesla = ElectricCar(120, 5, 'Tesla', 85)
tesla.start()
tesla.charge()
print(tesla.info())

bus = Bus(50, 40, 13)
bus.start()
print(bus.info())