class Flight:
    def __init__(self, flight_id, route, economy_seats, business_seats, price_economy, price_business):
        self.__flight_id = flight_id
        self.__route = route
        self.__economy_seats = economy_seats
        self.__business_seats = business_seats
        self.__price_economy = price_economy
        self.__price_business = price_business
        self.__sold_economy = 0
        self.__sold_business = 0

    # --- Свойства (инкапсуляция) ---
    @property
    def flight_id(self):
        return self.__flight_id

    @property
    def route(self):
        return self.__route

    @property
    def total_revenue(self):
        return self.__sold_economy * self.__price_economy + self.__sold_business * self.__price_business

    # --- Методы управления рейсом ---
    def sell_ticket(self, seat_type):
        """Покупка билета (эконом или бизнес)."""
        if seat_type == "economy":
            if self.__sold_economy < self.__economy_seats:
                self.__sold_economy += 1
                return True
            else:
                print(f"Нет мест в эконом-классе!")
                return False

        elif seat_type == "business":
            if self.__sold_business < self.__business_seats:
                self.__sold_business += 1
                return True
            else:
                print(f"Нет мест в бизнес-классе!")
                return False

    def cancel_ticket(self, seat_type):
        """Отмена билета (возврат)."""
        if seat_type == "economy" and self.__sold_economy > 0:
            self.__sold_economy -= 1
        elif seat_type == "business" and self.__sold_business > 0:
            self.__sold_business -= 1
        else:
            print(f"Ошибка отмены — билетов такого типа нет.")

    def change_prices(self, new_economy=None, new_business=None):
        """Изменение цен."""
        if new_economy:
            self.__price_economy = new_economy
        if new_business:
            self.__price_business = new_business

    def show_info(self):
        print(f"Рейс {self.__flight_id}: {self.__route}")
        print(f"   Эконом: {self.__sold_economy}/{self.__economy_seats} продано, цена: {self.__price_economy}")
        print(f"   Бизнес: {self.__sold_business}/{self.__business_seats} продано, цена: {self.__price_business}")
        print(f"   Выручка: {self.total_revenue} руб.\n")


class Client:
    def __init__(self, name, passport):
        self.name = name
        self.passport = passport
        self.ticket = None

    def buy_ticket(self, flight, seat_type):
        """Покупка билета на рейс."""
        if flight.sell_ticket(seat_type):
            self.ticket = {"flight_id": flight.flight_id, "seat_type": seat_type}
            print(f"Клиент {self.name} купил билет {seat_type} на рейс {flight.flight_id}\n")

    def cancel_ticket(self, flight):
        """Отмена купленного билета."""
        if self.ticket and self.ticket["flight_id"] == flight.flight_id:
            flight.cancel_ticket(self.ticket["seat_type"])
            print(f"Клиент {self.name} отменил билет на рейс {flight.flight_id}\n")
            self.ticket = None
        else:
            print(f"Нет активного билета для этого рейса.")


class Airline:
    def __init__(self, name):
        self.name = name
        self.__flights = {}

    def add_flight(self, flight):
        self.__flights[flight.flight_id] = flight
        print(f"Добавлен рейс {flight.flight_id}: {flight.route}\n")

    def remove_flight(self, flight_id):
        if flight_id in self.__flights:
            del self.__flights[flight_id]
            print(f"Рейс {flight_id} удален.\n")
        else:
            print("Рейс не найден.")

    def get_flight(self, flight_id):
        return self.__flights.get(flight_id, None)

    def show_all_flights(self):
        print(f"=== Рейсы авиакомпании {self.name} ===")
        for flight in self.__flights.values():
            flight.show_info()

    def total_revenue(self):
        total = sum(f.total_revenue for f in self.__flights.values())
        print(f"Общая выручка авиакомпании {self.name}: {total} руб.\n")
        return total


# === Пример использования ===
if __name__ == "__main__":
    # Создаем авиакомпанию
    airline = Airline("SkyWings")

    # Добавляем рейсы
    f1 = Flight("SW101", "Москва - Париж", 100, 10, 15000, 55000)
    f2 = Flight("SW202", "Москва - Дубай", 120, 15, 20000, 70000)

    airline.add_flight(f1)
    airline.add_flight(f2)

    # Клиенты
    client1 = Client("Иван Иванов", "AB123456")
    client2 = Client("Мария Петрова", "CD987654")

    # Покупка билетов
    client1.buy_ticket(f1, "economy")
    client2.buy_ticket(f1, "business")

    # Изменение цены
    f1.change_prices(new_economy=16000)

    # Отмена билета
    client1.cancel_ticket(f1)

    # Показ статистики
    airline.show_all_flights()
    airline.total_revenue()
