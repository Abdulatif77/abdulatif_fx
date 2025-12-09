tarif = {
    '3 часа': 150,
    '5 часа': 220,
    '7 часа': 330
}


class Client:
    def __init__(self, login, password, balance=0):
        self.login = login
        self.password = password
        self.balance = balance

    def check_balance(self):
        print(f"Ваш баланс: {self.balance} сом")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Пополнено на {amount} сом. Баланс: {self.balance} сом.")
        else:
            print("Некорректная сумма.")

    def buy_tarif(self, name):
        if name not in tarif:
            print("Такого тарифа нет.")
            return
        price = tarif[name]
        if self.balance >= price:
            self.balance -= price
            print(f"Вы купили тариф '{name}' за {price} сом.")
            print(f"Остаток: {self.balance} сом.")
        else:
            print("Недостаточно средств.")


class CompClub:
    def __init__(self):
        self.clients = {}

    def register_client(self):
        print("\nРегистрация")
        login = input("Создайте логин: ")
        if login in self.clients:
            print("Такой логин уже существует.")
            return
        password = input("Создайте пароль: ")
        self.clients[login] = Client(login, password)
        print(f"Регистрация успешна! Добро пожаловать, {login}!")

    def login_client(self):
        print("\nВход в систему")
        login = input("Введите логин: ")
        if login not in self.clients:
            print("Такого пользователя нет, нужно зарегистрироваться.")
            return None
        password = input("Введите пароль: ")
        if self.clients[login].password == password:
            print(f"Добро пожаловать в бойцовский клуб, {login}!")
            return self.clients[login]
        else:
            print("Неверный пароль.")
            return None

    def main_menu(self, client):
        while True:
            print("""
=== Меню ===
1. Проверить баланс
2. Пополнить баланс
3. Купить тариф
4. Выйти
""")
            choice = input("Выберите пункт: ")
            if choice == "1":
                client.check_balance()
            elif choice == "2":
                amount = int(input("Введите сумму пополнения: "))
                client.deposit(amount)
            elif choice == "3":
                print("\nДоступные тарифы:")
                for name, price in tarif.items():
                    print(f"{name} — {price} сом")
                t = input("Введите название тарифа: ")
                client.buy_tarif(t)
            elif choice == "4":
                print("До встречи, геймер!")
                break
            else:
                print("Неверный выбор.")


def main():
    club = CompClub()

    # Добавляем пример клиента
    club.clients["Agent007"] = Client("Agent007", "qwerty", 300)

    print("Добро пожаловать в компьютерный клуб 'Fight Club'!")
    played = input("Вы уже играли у нас? (да/нет): ").lower()

    if played == "нет":
        club.register_client()
    elif played == "да":
        client = club.login_client()
        if client:
            club.main_menu(client)
    else:
        print("Неверный ответ. Программа завершена.")


if __name__ == "__main__":
    main()
