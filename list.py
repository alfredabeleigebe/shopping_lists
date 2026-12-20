shopping_list = []
while True:
    user_input = input("Do you wish to add an item to the Shopping list?(y/n): ").lower()
    if user_input  == "y" or user_input == "yes":
        list = input("Type the item you wish to add to your list: ")
        shopping_list.append(list)
        print(shopping_list)
        continue
    elif user_input == "no" or user_input == "n":
        print(shopping_list)
        print("Thank you for using shopping list, goodbye")
        break
    else:
        print("Invalid input")
        continue
