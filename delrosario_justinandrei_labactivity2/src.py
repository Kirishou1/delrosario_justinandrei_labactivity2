Products = {
    "soldProducts": [{"orange": 20}, {"apple": 15}, {"banana": 90}],
    "productID": ("FruitsID", {"orange": 111, "apple": 222, "banana": 333}),
}
AvailableProducts = Products["soldProducts"]
def total(newInput, totalPrice):
    if newInput == "e":
        print(f"--> Overall total: ${totalPrice}")
        return totalPrice
    itemPrice = 0
    for product_dict in AvailableProducts:
        if newInput in product_dict:
            itemPrice = product_dict[newInput]
            break
    if itemPrice == 0:
        print(f"Sorry, {newInput} is not available.")
    else:
        totalPrice += itemPrice

    newInput = input("Enter the product/s you want to buy (or 'e' to exit): ").lower()
    return total(newInput, totalPrice)


if __name__ == "__main__":
    print("Products sold: ")

    for productName in AvailableProducts:
        name = list(productName.keys())[0]
        prices = list(productName.values())[0]
        print(f"{name.capitalize()} ({Products['productID'][1][name]}) - Price: ${prices}")
        
    userInput = input("Enter the product you want to buy: ").lower()
        
    print(f"Total: ${total(userInput, 0)}")

