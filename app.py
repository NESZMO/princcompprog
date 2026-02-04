from store import Inventory, Store
from storage import JSONStorage
from models import Manager

def login(managers):
    name = input("Name: ").lower()
    password = input("Password: ")
    return any(m.name == name and m.password == password for m in managers)

def adjust_managers(managers):
    print("\n--- ADJUST MANAGERS ---")
    print("1. Add manager")
    print("2. Remove manager")
    print("3. Back")

    choice = input("Choose option: ")

    # ----- ADD MANAGER -----
    if choice == "1":
        name = input("New manager name: ").lower()
        password = input("Password: ")
        managers.append(Manager(name, password))
        JSONStorage.save_managers(managers)
        print("Manager added successfully")

    # ----- REMOVE MANAGER -----
    elif choice == "2":
        if len(managers) == 1:
            print("Cannot remove the last manager")
            return

        print("\n--- MANAGERS ---")
        for i, m in enumerate(managers, start=1):
            print(f"{i}. {m.name}")

        index = int(input("Select manager to remove: ")) - 1

        if 0 <= index < len(managers):
            removed = managers.pop(index)
            JSONStorage.save_managers(managers)
            print(f"Manager '{removed.name}' removed successfully")
        else:
            print("Invalid selection")

def run_app():
    products = JSONStorage.load_products()
    managers = JSONStorage.load_managers()
    sales = JSONStorage.load_sales()

    inventory = Inventory(products)
    store = Store(inventory, sales)

    while not login(managers):
        print("Access denied\n")

    print("Access granted")

    while True:
        print("\n===== MANAGER MENU =====")
        print("1. Sell product")
        print("2. Add stock")
        print("3. View sales history")
        print("4. Adjust managers")
        print("5. Exit")

        choice = input("Choose option: ")

        # ----- SELL PRODUCTS -----
        if choice == "1":
            grand_total = 0

            while True:
                store.display_products()
                pid = int(input("Product ID: "))
                qty = int(input("Quantity: "))

                try:
                    total = store.sell(pid, qty)
                    grand_total += total

                    print(f"Amount: {total}")
                    print(f"Remaining stock: {inventory.get_stock(pid)}")

                except ValueError as e:
                    print(e)

                more = input("Sell another product? (yes/no): ").lower()
                if more != "yes":
                    print("\n===== SALES SUMMARY =====")
                    print(f"GRAND TOTAL: {grand_total}")

                    JSONStorage.save_products(products)
                    JSONStorage.save_sales(sales)
                    break

        # ----- ADD STOCK -----
        elif choice == "2":
            store.display_products()
            pid = int(input("Product ID: "))
            qty = int(input("Quantity to add: "))
            inventory.stock_in(pid, qty)
            JSONStorage.save_products(products)
            print("Stock updated successfully")

        # ----- VIEW SALES -----
        elif choice == "3":
            print("\n--- SALES HISTORY ---")
            if not sales:
                print("No sales yet")
            for s in sales:
                print(s.to_dict())

        # ----- ADJUST MANAGERS -----
        elif choice == "4":
            adjust_managers(managers)

        # ----- EXIT -----
        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option")
