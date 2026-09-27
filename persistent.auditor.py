

def addlist(definvent, b, c, histlog1):
    definvent.append([b, c, histlog1])
    return definvent




def input_values(definvent,histlog1):
    
    while True:
        productname = input("pls key in a product name:")
        if productname == "quit":
            print("you have quited")
            return 'quit'

        
        quantity = input("pls key in a quantity:")
        if quantity == "quit":
            print("you have quited")
            return 'quit'
        
        histlog1 += 1  
        
        addlist(definvent,productname,quantity,histlog1)

        return definvent, histlog1


def main():

    my_inventory = []
    Histlog = 1000

    while True:
        my_inventory, Histlog = input_values(my_inventory,Histlog)
        for list in my_inventory:
            print(list[0],list[1],list[2])






main()