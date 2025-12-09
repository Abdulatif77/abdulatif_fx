class BankAccount:
    def __init__(self, owner, pin_code, balance=0):
        self.__owner = owner
        self.__pin_code = pin_code
        self.__balance = balance

    def get_balance(self, pin):
        """Возвращает баланс, если пин верный"""
        if pin == self.__pin_code:
            print(f"Баланс: {self.__balance} сом")
            return self.__balance
        else:
            print("Неверный пин-код.")
            return None

    def deposit(self, amount):
        """Пополнение счёта"""
        if amount > 0:
            self.__balance += amount
            print(f"Счёт пополнен на {amount} сом. Текущий баланс: {self.__balance} сом.")
        else:
            print("Сумма должна быть положительной.")

    def withdraw(self, amount, pin):
        """Снятие денег"""
        if pin != self.__pin_code:
            print("Неверный пин-код.")
            return
        if amount <= 0:
            print("Некорректная сумма.")
            return
        if self.__balance >= amount:
            self.__balance -= amount
            print(f"Снято {amount} сом. Остаток: {self.__balance} сом.")
        else:
            print("Недостаточно средств.")

    def change_pin(self, old_pin, new_pin):
        """Смена пин-кода"""
        if old_pin == self.__pin_code:
            self.__pin_code = new_pin
            print("Пин-код успешно изменён.")
        else:
            print("Старый пин-код неверен.")

    def info(self):
        """Информация о владельце"""
        print(f"Владелец: {self.__owner}")
        print("Баланс: **** сом (скрыт)")


# === Пример использования ===
account = BankAccount("Айбек", 1234)
account.deposit(5000)
account.get_balance(1234)
account.withdraw(1000, 1234)
account.change_pin(1234, 5678)
account.get_balance(5678)
account.info()
