# def_my_inventory ----> grabs my_inventory to function
# def_start_quantity --> grabs start_quantity to function
# def_ histlog  -------> grabs histlog to function
# def_productname -----> grabs productname to function
# def_quantity --------> grabs quantity to function


def total_quantity(def_my_inventory,def_start_quantity):
        
        total_quantity = def_start_quantity + sum((item[1]) for item in def_my_inventory)
        return (total_quantity)


def addlist(def_my_inventory, def_productname, def_quantity, def_histlog):

    def_my_inventory.append([def_productname, def_quantity, def_histlog])
    return def_my_inventory


def save_inventory(def_my_inventory,def_start_quantity):
    
    current_quantity = total_quantity(def_my_inventory, def_start_quantity)
    
    with open("inventory.txt", "w") as file:
        file.write(f"Total Quantity: {current_quantity}\n")

    with open("inventory.txt", "a")as file:
        for item in def_my_inventory:
            file.write(f"Product: {item[0]}   Quantity: {item[1]}   Historylog: {item[2]}\n")


def load_quantity():

    with open("inventory.txt", "r") as file:
        lines = file.readlines()

    for line in lines:
        if line.startswith("Total Quantity:"):
            old_quantity = int(line.split(":")[1])
            return old_quantity

    return 0


def load_histlog():

    histlog = 1000

    with open("inventory.txt", "r") as file:
        for line in file:
            if "Historylog:" in line:
                histlog = int(line.split("Historylog:")[1])
    return histlog


def load_inventory():

    my_inventory = []

    with open("inventory.txt", "r") as file:
        for line in file:

            if line.startswith("Product:"):

                parts = line.split("   ")

                productname = parts[0].replace("Product: ", "")
                quantity = int(parts[1].replace("Quantity: ", ""))
                histlog = int(parts[2].replace("Historylog: ", ""))

                my_inventory.append([productname, quantity, histlog])
                

    return my_inventory


def print_output(def_my_inventory):
        with open("inventory.txt", "r") as file:
            for line in file:
                print(line)
            
        print("New Order Added")
        print("Product:", def_my_inventory[-1][0], " Quantity:", def_my_inventory[-1][1], " History log: ", def_my_inventory[-1][2])
        print("")
        print("Order successfully saved to Order.txt")


def input_values(def_my_inventory,def_histlog,def_start_quantity):
    
    while True:

        productname = input("pls key in a product name:")
        if productname == "quit":
            print("you have quited")
            return 'quit'
        
        quantity = input("pls key in a quantity:")
        if quantity == "quit":
            print("you have quited")
            return 'quit'
        if not quantity.isdigit():
            print("invalid input")
            continue
        
        quantity = int(quantity)
        def_histlog += 1
        addlist(def_my_inventory,productname,quantity,def_histlog)
        save_inventory(def_my_inventory, def_start_quantity)
        print_output(def_my_inventory)

        return def_my_inventory, def_histlog


def main():

    my_inventory = load_inventory()
    histlog = load_histlog()
    start_quantity = load_quantity()


    while True:

        outcome = input_values(my_inventory,histlog,start_quantity)

        if outcome == "quit":
            break
        my_inventory, histlog = outcome


main()