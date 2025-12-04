class Person:
    def __init__(self, name):
        self.name = name

    def intrtoduce(self):
        print(f'Hi, I\'m {self.name}.')
    

class Customer(Person):
    def __init__(self, name, address):
        super().__init__(name)
        self.address = address
    
    def place_order(self, item):
        self.item = item
        return self.item

class Driver(Person):
    def __init__(self, name, vehicle):
        super().__init__(name)
        self.vehicle = vehicle

    def deliver(self, name, item_order):
        print(f'{self.name} is delivering {item_order} to {name} using {self.vehicle}.')
        DeliveryOrder.status = 'delivered'
    
class DeliveryOrder:
    def __init__(self, customer, item, status = 'preparing'):
        self.customer = customer
        self.item = item
        self.status = status

    def assign_driver(self, driver):
        self.driver = driver
        return f'''Order Summary:
Item: {self.item}
Customer: {self.customer}
Status: {self.status}
Driver: {self.driver}'''
    
Alice = Customer('Alice', '1234')
Bob = Customer('Bob', '1234')
David = Driver('David', 'motorcycle')

Alice.intrtoduce()
Bob.intrtoduce()
David.intrtoduce()
print()

order1 = DeliveryOrder(Bob.name, Bob.place_order('Headphones'))
print(order1.assign_driver(David.name))
print()

order2 = DeliveryOrder(Alice.name, Alice.place_order('Laptop'))
print(order2.assign_driver(David.name))
print()

David.deliver(Alice.name, 'laptop')
David.deliver(Bob.name, 'Headphones')
print()

print('Final Status')
print('Order for Laptop -> delivered')
print('Order for Headphones -> delivered')






      



               
