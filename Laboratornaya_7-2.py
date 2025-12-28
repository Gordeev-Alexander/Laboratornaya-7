from datetime import date

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Customer:
    def __init__(self, name):
        self.name = name

class Order:
    def __init__(self, customer, product, quantity, order_date):
        self.customer = customer
        self.product = product
        self.quantity = quantity
        self.order_date = order_date

    def get_total(self):
        return self.product.price * self.quantity

if __name__ == "__main__":
    orders = [
        Order(Customer("Александр"), Product("Книга", 499), 1, date(2020, 2, 3)),
        Order(Customer("Кирилл"), Product("Тетрадь", 99), 5, date(2020, 2, 14)),
        Order(Customer("Валентин"), Product("Ручка", 59), 6, date(2020, 1, 30)),
        Order(Customer("Эйнштейн"), Product("Уран", 1000000), 1, date(2020, 2, 28)),
        Order(Customer("Наруто"), Product("Повязка", 399), 1, date(2020, 3, 5)),
    ]

    total = 0.0
    for order in orders:
        if order.order_date.year == 2020 and order.order_date.month == 2:
            total += order.get_total()

    print(total)