
toppings = ["pepperoni", "pineapple", "cheese", "sausage", "olives", "anchovies", "mushrooms"]
prices = [2, 6, 1, 3, 2, 7, 2]

num_two_dollar_slices = prices.count(2)
num_pizzas = len(toppings)

print("We sell " + str(num_pizzas) + " different kinds of pizza!")

pizza_and_prices = [[prices, toppings] for prices, toppings in zip(prices, toppings)]

pizza_and_prices.sort()
print("Sorted List:", pizza_and_prices)
cheapest_pizza = pizza_and_prices[0]
priciest_pizza = pizza_and_prices[-1]
print("Cheapest and Priceiest pizzas:", cheapest_pizza, ",", priciest_pizza)



pizza_and_prices.pop()
pizza_and_prices.insert(4, [2.5, "peppers"])

three_cheapest = pizza_and_prices[:3]
print("Three lowest-cost pizzas:", three_cheapest)
