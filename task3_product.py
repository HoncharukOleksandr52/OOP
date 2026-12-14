class Product:
    def __init__(self, price):
        self.price = price

    def discounted_price(self):
        return self.price * 0.9


if __name__ == "__main__":
    item = Product(1000)
    print(f"Початкова ціна: {item.price}")
    print(f"Ціна зі знижкою 10%: {item.discounted_price()}")
