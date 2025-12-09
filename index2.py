name = 'Aliya'
age = 16 
prof = 'Python developer'
bio = 'My name is'+ name + ', I am a' + prof + ' my age is ' + str(age)
# конкантенация это сложение строк с помощью +
print(bio)

###### функция format 
name2 = 'Aliya'
age2 = 16
prof2 = 'Python developer'
bio2= 'My name is {0}, I am  {1}  my age is {2}'. format(name2,prof2. age2) 

#индексы начинаются с 0
print(bio2)
# f-строки (форматированные строки)
bio3=f'My name is {name2}, I am {prof2} my age is {age2}'
print(bio3)


# индекция строк
s = 'Hello, World!'
names = 'Руслан, хадича'
print (names[0], names[8], names [16])
print (names.lower())
print (names.upper())
print (names[::-1]) # реверс строки
# срезы [start:stop:step]
print(names[0:10:3]) # c 0 по 5 индекс
