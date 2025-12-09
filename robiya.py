def analyze_journal(journal):
    while True:
     
        student_name = input("Введите имя ученика: ").title() 
        
        if student_name not in journal:
            print("Ученика нет в журнале.")
            return 
        student_grades = journal[student_name]
        
        total_grades = 0
        total_subjects = 0
        print(f"Оценки ученика {student_name}:")
        for subject, grades in student_grades.items():
            avg_grade = sum(grades) / len(grades)
            total_grades += sum(grades)
            total_subjects += len(grades)
            print(f"{subject}: {avg_grade:.2f}")
        
        overall_avg = total_grades / total_subjects
        print(f"Общая средняя оценка: {overall_avg:.2f}")
        
        if overall_avg >= 4.5:
            print("Отличник")
        elif overall_avg >= 3:
            print("Хорошист")
        else:
            print("Нужно подтянуть учёбу")
journal = {
    "Алиса": {"математика": [5, 4, 5], "русский": [4, 4, 3]},
    "Бек": {"математика": [3, 2, 4], "русский": [5, 5, 5]},
    "Дана": {"математика": [5, 5, 5], "русский": [4, 5, 4]}
}

analyze_journal(journal)
