# doing this to learn about data modeling
# DATA MODELING: the process of deciding how to represent
# real-world information inside a computer program
inventory = []

while True:
    print("\n===== RESTAURANT INVENTORY SYSTEM =====")
    print("1. Add Ingredient")
    print("2. View Inventory")
    print("3. Exit")

    choice = input("\nSelect an option: ")

    if choice == "1":
        ingredient_name = input("\nEnter ingredient name: ")
        quantity = float(input("\nEnter quantity: "))
        unit = input("\nEnter unit: ")
        cost_per_unit = float(input("\nEnter cost per unit: "))
        min_stock = float(input("\nEnter minimum stock: "))

        total_value = quantity * cost_per_unit

        ingredient = {
            "name": ingredient_name,
            "quantity": quantity,
            "unit": unit,
            "cost_per_unit": cost_per_unit,
            "min_stock": min_stock,
            "total_value": total_value
        }

        inventory.append(ingredient)

        print("\n===== INVENTORY SUMMARY =====")
        print(f"\nTotal Value: ${ingredient['total_value']:.2f}")

        if ingredient['quantity'] == 0:
            print("Status: Out of stock")
        elif ingredient['quantity'] <= ingredient['min_stock']:
            print("Status: Reorder required")
        else:
            print("Status: Sufficient Inventory")

    elif choice == "2":
        print("\n===== CURRENT INVENTORY =====")

        if not inventory:
            print("No ingredients in inventory.")

        else:
            for item in inventory:
                print(item["name"])

    elif choice == "3":
        print("Exiting inventory system...")
        print("Exited successfully.")
        break
    else:
        print("Invalid option. Please try again.")
