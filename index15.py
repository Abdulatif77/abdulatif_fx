class Computer:
    def __init__(self, comp_id, horly_late):
        self._id = comp_id
        self.__horly_late = horly_late
        self._is_busy = False # True-занят, False-свободен
        self._current_client = None
        self._hours = 0

    @property
    def id(self):
        return self.__id
    @property
    def horly_late(self):
        return self.__horly_late
    @horly_late.setter
    def horly_late(self, new_rate):
        if new_rate >=50 and new_rate <=1000:
            self.__horly_late = new_rate
            return self.__horly_late
        
    def start_session(self, client, hours):
        if self._is_busy:
            print(f"Комп {self.id} занят")
            return False
        cost = self.__horly_late * hours
        if client.pay(cost):
            self._is_busy = True # Комп занят 
            self._current_client = client
            self._hours = hours
            print(f"{client.name} наяал сиссию")
            return True
        else:
            print(f"не хватает деннег {client}")

    def end_session(self): # завершает сессию, считает оплату
        self._is_busy = False
        income = self.__horly_late * self._hours
        client_name=self._current_client.name
        print(f"Сессия завершена {client_name}")
        self._current_client = None
        self._hours = 0 
        return income
    
    def info(self):
        status = 'Занят' if self._is_busy else 'Свободен'
        print(f"Комп {self.id}:{status}")

class Client:
    def __init__(self, name, balance):
        self.name = name
        self._balance = balance
    @property
    def balance(self):
        return self._balance
    def add_balance(self, amount): # пополнение счёта.
        if amount >0 and amount<=10000:
            self._balance += amount
            print(f"Баланс пополнен на {amount}сом, теперь у вас {self._balance}")
        else:
            print("Введите коректное значение на ополнение")
            return False
        
    def pay(self, amount): # уменьшает баланс, есди хватает денег.
        if amount <= self._balance:
            self._balance -= amount
            return True
        return False

    def info(self):
        print(f"Имя: {self.name} на карте: {self._balance} сом")

class Club:
    def __init__(self, name):
        self.name = name
        self.computers = [] # список обьектов Computer
        self._income = 0 #защтщенный атрибут, выручка клуба

    def add_computer(self, computer):
        pass
    def find_free_computer(self):
        pass
    def serve_client(self, clint, hours):
        pass
    def end_all_sessions(self): # завершает все активные сессии
        pass
    def show_status(self): # показывает состояние всех компьютеров и доход 
        pass


    # Client 
    # Атрибуты: name, balance
    # методы:
    # pay(amount) - уменьшает баланс, если хватает денег.
    # add_balance(amount) - пополнение счета.
    # info() - информация о клиенте.