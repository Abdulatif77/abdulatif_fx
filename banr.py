class Person:
    def __init__(self, name, age, balance):
        self.name = name
        self.age = age
        self.balance = balance

    def deposit(self, amount):
        self.amount += amount
        return self.balance
    
    def withdraw(self, amount): 
        if amount<self.balance:
            self.balance-=amount
            print(f"Вы сняли {amount}сом, осталось: {self.balance}сом")
        else:
            print(f"Не достаточно денег, у вас осталось {self.balance}сом")

    def info(self):
        print(f"{self.name} Возраст: {self.age} Денег {self.balance} сом")

class Bank:
    def __init__(self, name):
        self.name = name # список объктов Person
        self.clients = [] # (депозиты, кредиты, рассрочки)
        self.products = [] # доход банка
        self.income = 0 

    def add_clients(self, client):
        self.clients.append(client)
        print(f"Клиент {client.name} добавлен")

    def add_product(self, product):
        self.product.append(product)
        print(f"Продукт добавлен")

    def add_income(self, amount):
        self.income += amount

    def calculate_total_profit(self):
        return self.income
    
    def show_clients(self):
        print("Наши клиенты: ")
        for i in self.clients:
            print(f". {i.info()}")

    def show_products(self):
        print("Наши клиенты: ")
        for i in self.clients:
            print(f". {i.info()}")




class BanrProduct:
    def __init__(self, client, amount, interest_rate, term_months):
        self.client = client #клиент
        self.amount = amount #сумма
        self.interest_rate = interest_rate #процентная ставка
        self.term_months = term_months #срок в месяцах

    def calculate_interest(self): # рассчитывает сумму процентом
        return self.amount * (self.interest_rate / 100) * (self.term_months / 12)
    
    def info(self):
        print(f"{self.client.name} сумма: {self.amount}сом, ставка: {self.interest_rate}%, срок: {self.term_months} мес")


class Deposit(BanrProduct):
    # Деньги клиента передаются банку, и по оканчании срока клиент получает сумму + проценты.
    def close_deposit(self, bank):
        if self.client.withdraw(self.amount):
            profit = self.calculate_interest()
            payout = self.amount + profit
            self.client.deposit(payout)
            bank.add_income(profit * 0.01) # банк забирает себе 10% от процентов
            print(f"Депозит закрыт: клиент {self.client.name} получил {payout} сом (включая {profit}сом в процентах)")
        else:
            print("Недостаточно денег чтобы открыть депозит")

            
        