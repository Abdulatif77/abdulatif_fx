tariffs = {
    "1 день": 150,
    "1 неделя": 800,
    "1 месяц": 2500,
    "3 месяца": 6000,
    "VIP-год": 15000
}


class Client:
    def __init__(self, username, password, age, phone, balance=300):
        self.username = username
        self.password = password
        self.age = age
        self.phone = phone
        self.balance = balance
        self.history = []
        self.visits = 0
        self.is_blocked = False

    def check_balance(self):
        print(f"\nВаш баланс: {self.balance} сом")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Баланс успешно пополнен на {amount} сом. Новый баланс: {self.balance} сом.")
        else:
            print("Введите корректную сумму пополнения.")

    def buy_tariff(self, tariff_name):
        if tariff_name not in tariffs:
            print("Такого тарифа нет.")
            return

        price = tariffs[tariff_name]
        if self.balance >= price:
            self.balance -= price
            self.history.append(tariff_name)
            bonus = int(price * 0.05)
            self.balance += bonus
            print(f"Вы купили абонемент '{tariff_name}' за {price} сом.")
            print(f"Начислен кэшбэк здоровья: {bonus} сом. Баланс: {self.balance} сом.")
        else:
            print("Недостаточно средств на балансе.")

    def show_history(self):
        if not self.history:
            print("История покупок пуста.")
        else:
            print("\nИстория покупок:")
            for item in self.history:
                print(f"— {item}")

    def transfer(self, other_client, amount):
        if amount <= 0:
            print("Сумма перевода должна быть положительной.")
            return
        if self.balance < amount:
            print("Недостаточно средств для перевода.")
            return
        self.balance -= amount
        other_client.balance += amount
        print(f"Переведено {amount} сом пользователю {other_client.username}. Баланс: {self.balance} сом.")

    def get_bonus_for_visit(self):
        self.visits += 1
        bonus = 50
        self.balance += bonus
        print(f"Вы получили бонус за посещение! +{bonus} сом. Ваш баланс: {self.balance} сом.")


class GymSystem:
    def __init__(self):
        self.clients = {}

    def register_client(self):
        print("\nРегистрация нового клиента")
        username = input("Введите имя и фамилию: ")
        if username in self.clients:
            print("Такой пользователь уже существует.")
            return
        password = input("Введите пароль: ")
        age = int(input("Введите возраст: "))
        phone = input("Введите номер телефона: ")

        client = Client(username, password, age, phone)
        self.clients[username] = client
        print(f"Регистрация прошла успешно! {username}, вам начислено 300 сом на счёт!")

    def login_client(self):
        print("\nВход в систему")
        username = input("Введите имя и фамилию: ")
        if username not in self.clients:
            print("Пользователь не найден. Пройдите регистрацию.")
            return None

        client = self.clients[username]
        if client.is_blocked:
            print("Аккаунт временно заблокирован.")
            return None

        for attempt in range(3):
            password = input("Введите пароль: ")
            if password == client.password:
                print(f"Добро пожаловать, {client.username}!")
                return client
            else:
                print("Неверный пароль.")
        client.is_blocked = True
        print("Аккаунт временно заблокирован из-за 3 неверных попыток.")
        return None

    def main_menu(self, client):
        while True:
            print("""
=== Главное меню ===
1. Проверить баланс
2. Пополнить баланс
3. Купить абонемент
4. Посмотреть историю покупок
5. Перевести деньги другому пользователю
6. Получить бонус за посещение
7. Выйти
""")
            choice = input("Выберите пункт меню: ")

            if choice == "1":
                client.check_balance()
            elif choice == "2":
                amount = int(input("Введите сумму для пополнения: "))
                client.deposit(amount)
            elif choice == "3":
                print("\nДоступные абонементы:")
                for k, v in tariffs.items():
                    print(f"{k} — {v} сом")
                tariff = input("Введите название тарифа: ")
                client.buy_tariff(tariff)
            elif choice == "4":
                client.show_history()
            elif choice == "5":
                recipient_name = input("Введите имя получателя: ")
                if recipient_name in self.clients:
                    amount = int(input("Введите сумму перевода: "))
                    client.transfer(self.clients[recipient_name], amount)
                else:
                    print("Пользователь не найден.")
            elif choice == "6":
                client.get_bonus_for_visit()
            elif choice == "7":
                print("Выход из системы. До свидания!")
                break
            else:
                print("Неверный выбор, попробуйте снова.")


# ==== Запуск программы ====
def main():
    gym = GymSystem()

    # Пример существующего клиента
    gym.clients["Алмаз Эшимбеков"] = Client(
        "Алмаз Эшимбеков", "12345", 25, "+996700123456", 2500
    )
    gym.clients["Алмаз Эшимбеков"].history = ["1 неделя", "1 месяц"]
    gym.clients["Алмаз Эшимбеков"].visits = 3

    print("Добро пожаловать в фитнес-клуб 'Iron Body PRO'!")
    answer = input("Вы уже зарегистрированы в Iron Body PRO? (да/нет): ").lower()

    if answer == "нет":
        gym.register_client()
    elif answer == "да":
        client = gym.login_client()
        if client:
            gym.main_menu(client)
    else:
        print("Неверный ответ. Завершение программы.")


if __name__ == "__main__":
    main()

