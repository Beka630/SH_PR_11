class Order:
    def __init__(self, id, customer):
        self.id = id
        self.customer = customer
        self.products = []
        self.total = 0

    def add_product(self, product):
        self.products.append(product)
        self.total += product.price

    def show_order(self):
        print(f"Order {self.id}, Total: {self.total}")