def get_expensive_products(prices):
    newList = []

    for price in prices:
        if price > 100:
            newList.append(price)

    return newList


prices = [120, 45, 300, 85, 150]

result = get_expensive_products(prices)
print(result)

