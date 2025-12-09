# Напиши программу "список дел".
# Пользователь может:
# 1. Посмотреть список дел.
# 2. Добавить новое дело.
# 3. Удалить дело по названию.
# 4. Отменить дело как выполненное.
# 5. выйти.
tasks = {
    'Сделать домашку': "не сделано",
    'Почистить зубы': "сделано",
}
usl = """
    1. Посмотреть список дел.
    2. Добавить новое дело.
    3. Удалить дело по названию.
    4. Отменить дело как выполненное.
    5. выйти."""
while True:
    print(usl)
    req = input("Выбирите действие")
    if req =='1':
     for key, value in tasks.items():
       print(f"{key} - {value}") 
    elif req == '2':
      print(tasks)
      new_tasks = input("Добавить дело").capitalize
      satatus = "не сделано"
      tasks[new_tasks] = satatus
      print(tasks)
    elif req == '3':
      print(tasks)
      del_task = input("Удалить дело: ").capitalize
      if del_task in tasks:
        del tasks[del_task]
        print(tasks)
      else:
        print("нет такого дела")
    elif req == '4':""