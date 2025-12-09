# *args, **kwags
# arguments

def add(*args):
    print(args)


add(7,7,8,9,5,6)

a = [5,6,7,8,9]
b = [1,2,*a,3,4]
print(b)

def sum2(*args):
    total = 0
    for n in args:
        total+=n
    print(f"Сумма: {total}")

sum2(4,5,5,6,7,8,9,0,5,6,7,90)

def printScore(student, *args):
    print(f"Имя: {student}")
    for sc in args:
        print(sc, end=', ')

printScore("Mao", 2,2,3,4,3,2)

# **kwags REYWORD ARGUMENTS - DICT {KEY:VALUE}
def show(**kwargs):
    for k,v in kwargs.items():
        print(f"{k}: {v}")

show(name='Mao', age=17, birth='12.12.2000', city="Bishkek")


def pets(owner, **kwargs):
    print(f"Хозяин: {owner}")

print('Zahid', dog='Bobik', cat='bruda', eats=['fish', 'meat', 'water'])

# Комбинация
# оператор **kwargs нельзя писать до *args, если сделаете то будет ошибка
# мы конечно же можем писать не только args и kwargs, но и совсем другими словами, но общепринятые  правила говорят писали именно так *args и **kwargs
def domo(*args, **kwargs):
    print('args =',args)
    print('kwargs =',kwargs)

demo(43, 3,4,5,6,7,56,7,8,9, age=45, hobbi='гимнастика', phone='redmi')
