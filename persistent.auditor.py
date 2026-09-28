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


def quit_log(def_my_inventory,def_start_quantity):

    current_quantity = total_quantity(def_my_inventory,def_start_quantity)
    with open("inventory.txt", "a") as file:
        file.write("-------------==============||Order List||================---------------\n")
        file.write(f"Total Quantity:  {current_quantity} \n")
        
        for list in def_my_inventory:
            file.write(f"Product: {list[0]}   Quantity: {list[1]}   Historylog: {list[2]}\n")
                                               

    # print("-------------==============||Order List||================---------------")
    
    # current_quantity = total_quantity(def_my_inventory,def_start_quantity)
    # print("Total Quantity: ", current_quantity)
    
    # for list in def_my_inventory:
    #     print("Product:", list[0], "  Quantity:", list[1], "  Historylog:", list[2])



def input_values(def_my_inventory,def_histlog,def_start_quantity):
    
    while True:
        productname = input("pls key in a product name:")
        if productname == "quit":
            print("you have quited")
            quit_log(def_my_inventory, def_start_quantity)
            return 'quit'

        
        quantity = int(input("pls key in a quantity:"))
        if quantity == "quit":
            print("you have quited")
            quit_log(def_my_inventory, def_start_quantity)
            return 'quit'
        
        def_histlog += 1  
        
        addlist(def_my_inventory,productname,quantity,def_histlog)
        
        return def_my_inventory, def_histlog


def main():

    my_inventory = []
    Histlog = 1000
    start_quantity = 0


    while True:
        my_inventory, Histlog = input_values(my_inventory,Histlog,start_quantity)

        # print("-------------==============||Order List||================---------------")

        # current_quantity = total_quantity(my_inventory,start_quantity)
        # print("Total Quantity: ", current_quantity)

        # for list in my_inventory:
        #     print("Product:", list[0], "  Quantity:", list[1], "  Historylog:", list[2])









main()