class Tour:
    def __init__(self, id, price, days):
        self.__id = id
        self.__price = None #приватный атрибут price
        self.price = price # 
        self._is_booked = False
        self._client = None
        self._days = days

    @property
    def id(self):
        return self.__id
    
    @property
    def price(self):
        return self.__price
    
    @price.setter
    def price(self, value):
        if value >= 5000:
            self.__price = value
        else:
            print('цена не может быть ниже 500 мин сом')

    def book(self, client): # бронирует тур, делает его недоступным, если клиент оплатил.
        if self._is_booked:
            return False
        self._is_booked = True # делает его недоступным True не доступно,Folse не доступно
    def info(self):
        return {
            'id': self.__id,
            'price': self.__price,
            'days': self._days,
            'is_booked': self._is_booked,
            'client': self._client, 
        } 