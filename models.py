from abc import ABC, abstractmethod

# ---------- ABSTRACTION ----------
class Product(ABC):
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self._price = price
        self._quantity = quantity

    def add_stock(self, amount):
        self._quantity += amount

    def remove_stock(self, amount):
        if amount > self._quantity:
            raise ValueError("Insufficient stock")
        self._quantity -= amount

    def get_quantity(self):
        return self._quantity

    @abstractmethod
    def calculate_total(self, quantity):
        pass

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "id": self.product_id,
            "name": self.name,
            "price": self._price,
            "quantity": self._quantity
        }


class Alcohol(Product):
    def calculate_total(self, quantity):
        return self._price * quantity * 1.10  # tax


class SoftDrink(Product):
    def calculate_total(self, quantity):
        return self._price * quantity


class Manager:
    def __init__(self, name, password):
        self.name = name
        self.password = password

    def to_dict(self):
        return {"name": self.name, "password": self.password}


class Sale:
    def __init__(self, product_id, quantity, total):
        self.product_id = product_id
        self.quantity = quantity
        self.total = total

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "quantity": self.quantity,
            "total": self.total
        }
