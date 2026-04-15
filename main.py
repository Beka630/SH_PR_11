from models.user import Customer
from models.product import Product
from models.order import Order

# create customer
customer = Customer(1, "Ali", "ali@mail.com")

# create product
product = Product(1, "Laptop", 1000, 5)

# create order
order = Order(1, customer)
order.add_product(product)

order.show_order()