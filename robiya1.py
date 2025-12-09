def airline_booking(flights):
    # Инициализация корзины покупок и общей суммы
    cart = {}
    total_amount = 0
    while True:        
        city = input("Введите город для покупки билетов (или 'выход' для завершения): ").strip().title()
        if city.lower() == 'выход':
            break        
        if city not in flights:
            print("Такого направления нет.")
            continue
        flight_info = flights[city]
        if flight_info["места"] == 0:
            print("Билеты закончились.")
            continue
        try:
            num_tickets = int(input(f"Введите количество билетов для направления {city}: "))
        except ValueError:
            print("Пожалуйста, введите целое число для количества билетов.")
            continue 
        if num_tickets > flight_info["места"]:
            print("Недостаточно мест.")
            continue 
        flight_info["места"] -= num_tickets
        cart[city] = cart.get(city, 0) + num_tickets
        total_amount += flight_info["цена"] * num_tickets
    if total_amount > 20000:
        total_amount *= 0.8
        print("Применена скидка 20%!")
   
    print("\nСписок купленных билетов:")
    for city, count in cart.items():
        print(f"{city}: {count} билетов")

    print(f"Общая стоимость: {total_amount:.2f} сом")
    
    print("\nОстаток мест по направлениям:")
    for city, flight_info in flights.items():
        print(f"{city}: {flight_info['места']} мест")
flights = {
    "Москва": {"цена": 8000, "места": 5},
    "Стамбул": {"цена": 12000, "места": 3},
    "Париж": {"цена": 15000, "места": 2},
    "Бишкек": {"цена": 5000, "места": 6}
}

airline_booking(flights)