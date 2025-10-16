class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total_price(self):
        return self.price * self.quantity

    def display_info(self):
        total = self.calculate_total_price()
        print(f"Інформація про товар: {self.name}")
        print(f"  Ціна за одиницю: {self.price:.2f} грн")
        print(f"  Кількість: {self.quantity} шт.")
        print(f"  Загальна вартість: {total:.2f} грн")

book = Product('Підручник по Python', 120, 2)
book.display_info()
print('-' * 40)

milk = Product('milk', 40, 5)
milk.diplay_info()
print('-' * 40)
