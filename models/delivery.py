class Delivery:
    def __init__(self, address):
        self.address = address
        self.status = "Preparing"

    def send(self):
        self.status = "Shipped"
        print("Order shipped")