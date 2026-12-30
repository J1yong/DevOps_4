import json
import sys

def add_product(latest_id, inventory):
    while True:
        try:
            print("--------------------------------------------------")
            print("Current Orders: ")
            for item in inventory:
                print(f"{item[0]}, {item[1]}, {item[2]}")
            print("\n")

            id = latest_id
            name = str(input("Enter Product Name: "))
            stock = input("Enter Stock: ")
            if stock == "quit":
                print("program quited")
                sys.exit()

            stock = int(stock)
            if stock <= 0:
                print("invalid input! quantity must be a positive integer!")
                continue
            inventory.append([id, name, stock])

            print("\n")
            print("New Order Added: ")
            print(f"{id}, {name}, {stock}")
            print("\n")
            print("order successfully saved to inventory.json")
            break

        except ValueError:
            print("invalid input! quantity must be a number!")


def Latest_id(inventory):
    if len(inventory) <= 0:
        return 1001
    
    elif len(inventory) >= 0:
        id = []
        for item in inventory:
            id.append(item[0])

        return int(max(id)) + 1


def load_file(INVENTORY_FILE, inventory):
    try:
        with open (INVENTORY_FILE, 'r') as file:
            data = json.load(file)
            for item in data:
                inventory.append(item)
            print("file loaded to inventory!")
            return inventory
    except json.JSONDecodeError:
        print("Invalid file")


def save_file(INVENTORY_FILE, inventory):
    with open (INVENTORY_FILE, 'w') as file:
        json.dump(inventory, file, indent = 4)


def main():
    inventory = []
    INVENTORY_FILE = "inventory.json"

    load_file(INVENTORY_FILE, inventory)
    while True:
        latest_id = Latest_id(inventory)
        add_product(latest_id, inventory)
        save_file(INVENTORY_FILE, inventory)


main()