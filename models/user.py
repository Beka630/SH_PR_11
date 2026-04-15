class User:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

    def login(self):
        print(f"{self.name} logged in")


class Customer(User):
    def __init__(self, id, name, email):
        super().__init__(id, name, email)
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)


class Admin(User):
    def manage_products(self):
        print("Admin manages products")