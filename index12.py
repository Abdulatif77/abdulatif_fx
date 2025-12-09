# Задача: "Учёт учеников с сохранением данных"
# 1. Добавление ученика
# Запрашивает имя, возраст, балл и любимый предмет.
# Проверяет:
# длину имени (не более 16 и не менее 3 символов):
# что возраст введён число.
# После добавления сразу сохраняет обновлённый словарь в students.txt.
# 2.Удаление ученика
# Запрашивает имя и удаляет уго, если найден.
# После удаления записывает изменения в students.txt.
# 3. Прсмотр всех учеников 
# Выводит всех учеников построчно:
# Имя: Aman / Возраст:L 16 лет
#     Балл: 4.8 / Любимый предмет: Математика
# Загружает данные из файла перед показом (если файл существует).
# 4.Изменение данных ученика
# Запрашивает имя.
# Позволяет изменить:
# 1 - возраст
# 2 - балл 
# 3 - любимый предмет
# После изменения данные сохраняются в students.txt
# 5. Выход из программы





import json
import os
FILENAME = "students.txt"
def load_students():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r", encoding="utf-8") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}
def save_students(students):
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)
def add_student(students):
    name = input("Введите имя ученика (3-16 символов): ").strip()
    if not (3 <= len(name) <= 16):
        print("Ошибка: имя должно быть от 3 до 16 символов.")
        return
    if name in students:
        print("Ошибка: ученик с таким именем уже существует.")
        return
    try:
        age = int(input("Введите возраст: "))
    except ValueError:
        print("Ошибка: возраст должен быть числом.")
        return
    try:
        grade = float(input("Введите балл (например, 4.8): "))
    except ValueError:
        print("Ошибка: балл должен быть числом.")
        return
    subject = input("Введите любимый предмет: ").strip()
    students[name] = {
        "age": age,
        "grade": grade,
        "subject": subject
    }
    save_students(students)
    print(f"Ученик {name} успешно добавлен.")
def delete_student(students):
    name = input("Введите имя ученика для удаления: ").strip()
    if name in students:
        del students[name]
        save_students(students)
        print(f"Ученик {name} удалён.")
    else:
        print("Ученик не найден.")
def view_students(students):
    if not students:
        print("Список учеников пуст.")
        return
    print("\nСписок учеников:")
    for name, info in students.items():
        print(f"Имя: {name} / Возраст: {info['age']} лет")
        print(f"    Балл: {info['grade']} / Любимый предмет: {info['subject']}")
    print()
def edit_student(students):
    name = input("Введите имя ученика для изменения: ").strip()
    if name not in students:
        print("Ученик не найден.")
        return
    print("Что вы хотите изменить?")
    print("1 - Возраст")
    print("2 - Балл")
    print("3 - Любимый предмет")

    choice = input("Ваш выбор: ").strip()
    if choice == "1":
        try:
            new_age = int(input("Введите новый возраст: "))
            students[name]['age'] = new_age
        except ValueError:
            print("Ошибка: возраст должен быть числом.")
            return
    elif choice == "2":
        try:
            new_grade = float(input("Введите новый балл: "))
            students[name]['grade'] = new_grade
        except ValueError:
            print("Ошибка: балл должен быть числом.")
            return
    elif choice == "3":
        new_subject = input("Введите новый любимый предмет: ").strip()
        students[name]['subject'] = new_subject
    else:
        print("Неверный выбор.")
        return
    save_students(students)
    print(f"Данные ученика {name} обновлены.")
def main():
    while True:
        students = load_students()
        print("\nМеню:")
        print("1 - Добавить ученика")
        print("2 - Удалить ученика")
        print("3 - Посмотреть всех учеников")
        print("4 - Изменить данные ученика")
        print("5 - Выход")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            delete_student(students)
        elif choice == "3":
            view_students(students)
        elif choice == "4":
            edit_student(students)
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()

    