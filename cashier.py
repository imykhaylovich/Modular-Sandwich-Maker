class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        """Returns the total calculated from coins inserted.
           Hint: include input() function here, e.g. input("how many quarters?: ")"""
        print("Please insert coins.")
        dollars = int(input("How many dollars?: "))
        half_dollars = int(input("How many half dollars?: "))
        half_dollars = half_dollars * 0.50
        quarters = input("how many  quarters?:")
        quarters = int(quarters) * 0.25
        nickels = input("how many  nickels?:")
        nickels = int(nickels) * 0.05
        amount = dollars + half_dollars + quarters + nickels
        return round(amount, 2)

    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        money = coins
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        if money < cost:
            print("Sorry that's not enough money. Money refunded.")
            return False
        else:
            result = round(money - cost, 2)
            print(f"Here is ${result} in change.")
            return True
