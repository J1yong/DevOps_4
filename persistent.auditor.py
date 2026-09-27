


def input_values():
    
    while True:
        productname = input("pls key in a product name:")
        if productname == "quit":
            print("you have quited")
            return 'quit'

        
        quantity = input("pls key in a quantity:")
        if quantity == "quit":
            print("you have quited")
            return 'quit'

        







def main():
    my_inventory = []
    Histlog = 1000

    input_values()



main()