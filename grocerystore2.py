products = [ ]
def add_product(**item):
    products.append(item)

def show_product():
    for item in products:
        for keys , value in item.items():
            print(f"{keys} : {value}")
        print("-" * 20)
        
def search_product():
    found = False
    for item in products:
        if item["name"] == user1.lower():
            found = True
            for keys , value in item.items():
                print(f"{keys} : {value}")
            print("<<search successful>>")
            print("-" * 20) 
    if not found:
        print("not found! Enter correct product name<<< ")    
                   

def update_product():
    found = False
    for item in products:
        if item["name"] == user2.lower():
            found = True
            item["name"] = new_name
            item["price"] = new_price
            item["quantity"] = new_quantity
            item["category"] = new_category
            for keys , value in item.items():
                print(f"{keys} : {value}")
            print("<<update successful>>")
            print("-" * 20) 
    if not found:
        print("not found! Enter correct product name<<< ")
                 
def delete_product():
    found = False
    for item in products:
        if item["name"] == user3.lower():
            found = True
            products.remove(item)
            print("<<delete successful>>")
            print("-" * 20)
    if not found:
        print("not found! Enter correct product name<<< ")

def buy_products():
    found = False
    for item in products:
        if item["name"] == user4.lower():
            found = True
            if buy_quantity <= item["quantity"]:
                total_fare = item["price"] * buy_quantity
                gst = (total_fare * 18) / 100
                total_bill = total_fare + gst
                print("\n$TOTAL BILL$")    
                print("Your buy Product:",user4) 
                print("Your product Quantity:",buy_quantity)   
                print("Your bill:", total_fare,"$")
                print("Include '18%' gst:", gst,"$")
                print("Your toal bill with '18%' GST:", total_bill,"$")
                print("thanks for shopping") 
                print("-" * 20)
                item["quantity"] = item["quantity"] - buy_quantity      
                    
            else:
                print("insufficent qauntity") 
             
              

    if not found:
        print("Not found! No product available")            
               

         
while True:
    print("\n<^>GROCERY STORE<^>")
    print("1.Add products")
    print("2.Show products")
    print("3.Search products")
    print("4.Update products")
    print("5.Delete products")
    print("6.Buy products")
    print("7 Exit")
    try:
        choice = int(input("Choose one of these:"))
        
    except:
        print("value error! please enter a valid number:")
        continue
        

    if choice == 1:
        name = input("Enter product name:")
        price = int(input("Enter product price:"))
        quantity = int(input("Enter products quantity:"))
        category = input("Enter product category:")
        add_product(name=name, price=price,quantity=quantity,category=category)
        print("Add successsful") 

    elif choice == 2:
        if len(products) == 0:
            print("No product add.")
            print("please attempt first option.")

        else:
            print("-" * 20)
            show_product()

    elif choice == 3:
        if len(products) == 0:
            print("No product add.")
            print("please attempt first option.")

        else:
            user1 = input("Enter product name to search:")
            print("-" * 20)
            search_product()
            
    elif choice == 4:
        if len(products) == 0:
            print("No product add.")
            print("please attempt first option.")
        else:
            user2 = input("Enter product name to update:")
            new_name = input("Enter new name:")   
            new_price = int(input("Enter new price:"))
            new_quantity = int(input("Enter new quantity:"))
            new_category = input("Enter new category:")
            print("-" * 20)
            update_product()

    elif choice == 5:
        if len(products) == 0:
            print("No product add.")
            print("please attempt first option.")

        else:
            user3 = input("Enter product name delete:")
            print("-" * 20) 
            delete_product()

    elif choice == 6:
        if len(products) == 0:
            print("No product add.")
            print("please attempt first option.")

        else:
            user4 = input("Enter product name to buy:")
            buy_quantity = int(input("Enter buy quantity:"))
            print("-" * 20)
            buy_products()

    elif choice == 7:
        user5 = input("Do you want to exit(Yes/No):")
        if user5.lower() == "yes":
            print("<exit successful>")
            break
            
        else:
            print("<continue Your shopping>")
            continue    







                
    
        
    

        
    
        


   



