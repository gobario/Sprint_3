class OnlineSalesRegisterCollector:
    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    @property
    def number_items(self):
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        if len(name) > 40 or len(name) == 0:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -= 1

    def check_amount(self):
        total = []
        result = 0
        for i in self.__name_items:
            total.append(self.__item_price[i])
        if len(self.__name_items) > 10:
            result = sum(total) * 0.9
        else:
            result = sum(total)
        return result
    
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        result = 0
        for i in self.__name_items:
            if self.__tax_rate[i] == 20:
                twenty_percent_tax.append(i)
                total.append(self.__item_price[i])
                if len(self.__name_items) < 10:
                    result += self.__item_price[i] * 0.2
                else:
                    result += self.__item_price[i] * 0.9 * 0.2
        return result
    
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        result = 0
        for i in self.__name_items:
            if self.__tax_rate[i] == 10:
                ten_percent_tax.append(i)
                total.append(self.__item_price[i])
                if len(self.__name_items) < 10:
                    result += self.__item_price[i] * 0.1
                else:
                    result += self.__item_price[i] * 0.9 * 0.1
        return result
    
    def total_tax(self):
        result = self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
        return result
    
    @staticmethod
    def get_telephone_number(telephone_number):
        if not isinstance(telephone_number, int):
            raise ValueError('Необходимо ввести цифры')
        elif len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            return  f'+7{telephone_number}'