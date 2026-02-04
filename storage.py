import json
from models import Alcohol, SoftDrink, Manager, Sale

class JSONStorage:

    @staticmethod
    def load_products():
        products = {}
        with open("data.json", "r") as f:
            for item in json.load(f):
                cls = Alcohol if item["type"] == "Alcohol" else SoftDrink
                products[item["id"]] = cls(
                    item["id"],
                    item["name"],
                    item["price"],
                    item["quantity"]
                )
        return products

    @staticmethod
    def save_products(products):
        with open("data.json", "w") as f:
            json.dump([p.to_dict() for p in products.values()], f, indent=4)

    @staticmethod
    def load_managers():
        with open("managers.json", "r") as f:
            return [Manager(**m) for m in json.load(f)]

    @staticmethod
    def save_managers(managers):
        with open("managers.json", "w") as f:
            json.dump([m.to_dict() for m in managers], f, indent=4)

    @staticmethod
    def load_sales():
        try:
            with open("sales.json", "r") as f:
                return [Sale(**s) for s in json.load(f)]
        except FileNotFoundError:
            return []

    @staticmethod
    def save_sales(sales):
        with open("sales.json", "w") as f:
            json.dump([s.to_dict() for s in sales], f, indent=4)
