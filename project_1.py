
print(" 🤠 Wel_Come To Python Restaurant 😋 ")

menu={
    'Pizza':125,
    'Pasta':100,
    'chai':20,
    'Berger':150,
    "Salad":75,
    "Coffee":110
}

print("Your menu is ...👇")
print("Pizza: Rs 125 \n pasta: Rs 100 \n chai: Rs 20 \n Berger: 150 \n Salad: 75 \n Coffee: 110")

Total_price=0

item_1=input("Enter your first iteam: ")
if item_1 in menu:
   
    Total_price+=menu[item_1]
    print("your order is  conforming ...")
item=input(" Are you want to order another item(Yes/No): ")
if(item=="Yes"):
        item_2=input("Enter the another item what you want: ")
        if item_2 in menu:
            print("Your item is successfully Ordered ☺️..")
            Total_price+=menu[item_2]
            conform=input("Are you want to order another item(Yes/No):")
            if(conform=="Yes"):
                item_3=input("Enter the 3rd item: ")
                if item_3 in menu:
                    print("your item 3rd is successfully ordered..😍")
                    Total_price+=menu[item_3]
                    print("Your total bill is : ",Total_price)
                else:
                    print("soorry this item is not avaibale in this time .. ")
            elif(conform=="No"):
                print("Thank you for Comming...☺️")
                print(f"Your total bill is :",Total_price)
        else:
            print("Sorry this item is not available😒..")
elif(item=="No"):
 print("Thank You for conforming..💕")
 print(Total_price)
