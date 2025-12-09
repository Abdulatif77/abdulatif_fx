listPass = {'Gena': 'qwerty'}
login = input("Введите логин: ")
n = 1
if login in listPass:
    while n < 4:
        password = input("Введите пароль: ")
        if password == listPass[login]:
            print("Успешно")
        else:
            print(f"Неправильный пароль, попыток {n} из 3x")
            n += 1
    print("Заходите через 5 минут")
else:
    print("Not user")        
   


# Тернарный оператор
# list comprehension - генератор списков
# chislo = [i for i in renge(100) if i % 2 ==0]
# print(chislo)

# Работа с файлами r w a x b rb wb


# функции 
#     встроенные
#         print() input() type() len() map() filter() пользовательский
#         lambda - анонимные функции, функции без имени
#         def - именем и возможно с параметрами или без


# ООР - ООП - объектно-ориентированное прозраммирование
class Student:
    def __init__(self, fullname, age, group): # конструктор
        self.fullname = fullname # атрибуты
        self.__age = age # атрибуты
        self._group = group # атрибуты класса

    def info(self): # метод класса
        return f"{self.fullname} {self.__age} {self._group}"
    
st = Student('Denis Denisov', 17, )
        