# Boudreaux & Thibodeaux's  Bakery Program

# Prices of bakery items
menu_items = {
    1: {"name": "Muffin", "price": 5.95},
    2: {"name": "King Cake Slice", "price": 4.95},
    3: {"name": "Crossaint", "price": 3.95},
    4: {"name": "Scone", "price": 3.75}
}

#Sale tax rate
sales_tax_rate = 0.0945

def display_menu():
    print("Boudreaux & Thibodeaux's Bakery")
    for number, item in menu_items.items():
        print (f"{number}. {item['name']}: ${item['price']:.2f}")
    print("enter the appropriate number of the menu item or 'DONE' when order is complete:")

def process_order():
    order_total = 0.0
    order_details = []

    while True:
        display_menu()
        user_input = input()
        
        if user_input.strip().upper() =="DONE":
            break

        #validate item choice
        try:
            item_choice = int(user_input)
            if item_choice not in menu_items:
                print("I'm sorry, that is not an appropriate response.")
                continue
        except ValueError:
            print("I'm sorry, that is not an appropriate response.")
            continue
        #prompt for quantity
        try:
            quantity = int(input(f"How many of that item would you like to order? "))
            if quantity <= 0:
                print("please enter a positive number for the quantity.")
                continue
        except ValueError: 
            print("please enter a valid number for the quantity.")
            continue
        #Calculate item cost and add to total
        item = menu_items[item_choice]
        item_cost = item["price"] * quantity
        order_total += item_cost

        #Store order details 
        order_details.append(f"You have ordered {quantity} {item['name']}(s) for ${item['price']:.2f} each")
        
        #confirm order
        print(order_details[-1])

    # calculate total with sales tax
    total_with_tax = order_total * (1 + sales_tax_rate)

    # print final total 
    print("\nYour total is: ${:.2f}".format(total_with_tax))
          
# Run the program
process_order()