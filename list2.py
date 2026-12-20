shopping_list = []
while True:
    list = input("Enter an item to add to the list.(Type 'done' to finish list): ").lower()
    if list == "done":
            if shopping_list == []:
                print("Thank you for using Shopping list")
                break
            else:
                print(f"Thank you for using shopping list, here is your list: \n{shopping_list}")
            break
    else:
        shopping_list.append(list)
        continue
