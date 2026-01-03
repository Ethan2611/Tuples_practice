



groceries=("apple","banana","meat","eggs","soap")
choice=input("Enter the item ")
if choice in groceries:#To see if an item exists in the tuple
    print("The item exists in the Tuple")
else:
    print("The item does not exist")

if "eggs" not in groceries:#To see if an item exists in the tuple
    print("The item does not exist in the Tuple")
else:
    print("The item exists in the Tuple")
