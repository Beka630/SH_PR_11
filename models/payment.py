class Payment:
    def __init__(self, amount):
        self.amount = amount
        self.status = "Pending"

    def process(self):
        self.status = "Paid"
        print("Payment successful")