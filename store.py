from models import Sale

class Inventory:
    def __init__(self, products):
        self.products = products

    def stock_in(self, product_id, quantity):
        self.products[product_id].add_stock(quantity)

    def stock_out(self, product_id, quantity):
        self.products[product_id].remove_stock(quantity)

    def get_stock(self, product_id):
        return self.products[product_id].get_quantity()


class Store:
    def __init__(self, inventory, sales):
        self.inventory = inventory
        self.sales = sales

    def display_products(self):
        print("\n--- PRODUCTS ---")
        for p in self.inventory.products.values():
            print(
                f"{p.product_id}. {p.name} | "
                f"Price: {p.calculate_total(1)} | "
                f"Stock: {p.get_quantity()}"
            )

    def sell(self, product_id, quantity):
        product = self.inventory.products[product_id]
        total = product.calculate_total(quantity)

        self.inventory.stock_out(product_id, quantity)
        self.sales.append(Sale(product_id, quantity, total))

        return total
