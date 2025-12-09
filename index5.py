# Функции - это кусочук кода который мы можем написать один раз и  используем множество раз
# она помогаетЖ
# 1) не повторять один итож же код
# 2) делает программу окуратнее и понятнее
# 3) Удобно передавать данные внутрь и получать результат 

# функции бывают двух видов:
    #   1) встроенные функции print(), input(), type(), len() list(), dict() и т.п.
        # 2) пользовательские функции, те функции что мы пишем сами через def, они бывают с аргументами и без аргументов
# def - исп только тогда когда мы создаем фуекцию

# функция без аргументов
def HelloPrint():
    return 'Hello world'

print(HelloPrint())
  
#   функция с аргументами
def HelloPrint(name):
    return f'Hello world {name}'

print(HelloPrint("Bilal"))
# Создайте калькулятор используя функцию, цикл, условие и ввод и вывводы данных
def calc(num1, simbol, num2):
    while True:
        if simbol =='+':
            return num1+num2
        elif simbol == '-':
            return num1-num2
        elif simbol == '*':
             return num1*num2
        elif simbol == '/':
             return num1/num2
        elif simbol == '**':
             return num1**num2
        elif simbol == '//':
             return num1//num2
        elif simbol == '%':
             return num1%num2
        else:
            print("пишите только символы")
            
        
a = int(input("Первое:"))
s = input("Символ + - * / ** // % ")
b = int(input("Второе:"))
print(calc(a,s,b))

