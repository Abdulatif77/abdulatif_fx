def cinema_booking(cinema):
    # Инициализация корзины и общей суммы
    cart = {}
    total_amount = 0
    while True:
        
        movie = input("Введите название фильма (или 'выход' для завершения): ").title()
         
        if movie.lower() == 'выход':
            break
        
        if movie not in cinema:
            print("Такого фильма нет в кинотеатре.")
            continue
        movie_info = cinema[movie]
       
        if movie_info["места"] == 0:
            print("Билеты на этот фильм закончились.")
            continue
        
        try:
            num_tickets = int(input(f"Введите количество билетов для фильма {movie}: "))
        except ValueError:
            print("Пожалуйста, введите целое число для количества билетов.")
            continue
         
        if num_tickets > movie_info["места"]:
            print("Недостаточно билетов.")
            continue
         
        movie_info["места"] -= num_tickets
        cart[movie] = cart.get(movie, 0) + num_tickets
        total_amount += movie_info["цена"] * num_tickets
     
    if total_amount > 1000:
        total_amount *= 0.9
        print("Применена скидка 10%!")
     
    print("\nСписок купленных билетов:")
    for movie, count in cart.items():
        print(f"{movie}: {count} билетов")
    print(f"Итоговая сумма: {total_amount:.2f} сом")
cinema = {
    "Аватар": {"цена": 400, "места": 5},
    "Дюна": {"цена": 350, "места": 3},
    "Шрек": {"цена": 200, "места": 10},
    "Чебурашка": {"цена": 250, "места": 4}
}

cinema_booking(cinema)