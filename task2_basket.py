class Basket:
    def __init__(self, items=None):
        if items is None:
            self.items = []
        else:
            self.items = items


if __name__ == "__main__":
    a, b = Basket(), Basket()
    a.items.append('яблуко')
    print(b.items)  # Виведе: []
