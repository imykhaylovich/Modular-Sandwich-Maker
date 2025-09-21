import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
machine = SandwichMaker(resources)
cashier = Cashier()




def main():
    while True:
        user_input = input("What would you like? (small/ medium/ large/ off/ report):")
        if user_input == "report":
            print(f"Bread: {machine.machine_resources['bread']} slice(s)")
            print(f"Ham: {machine.machine_resources['ham']} slice(s)")
            print(f"Cheese: {machine.machine_resources['cheese']} ounce(s)")
            continue

        if user_input == "off":
            break
            # small
        if user_input == "small":
            ingredients = recipes["small"]["ingredients"]
            costof = recipes["small"]["cost"]
            ok, missing = machine.check_resources(ingredients)
            if not ok:
                print(f"Sorry there's not enough {missing}.")
                continue
            total = cashier.process_coins()
            if not cashier.transaction_result(total, costof):
                continue
            machine.make_sandwich("small", ingredients)
            print("small sandwich is ready. Bon appetit!")
            # medium
        if user_input == "medium":
            ingredients = recipes["medium"]["ingredients"]
            costof = recipes["medium"]["cost"]
            ok, missing = machine.check_resources(ingredients)
            if not ok:
                print(f"Sorry there's not enough {missing}.")
                continue
            total = cashier.process_coins()
            if not cashier.transaction_result(total, costof):
                continue
            machine.make_sandwich("medium", ingredients)
            print("medium sandwich is ready. Bon appetit!")
            # large
        if user_input == "large":
            ingredients = recipes["large"]["ingredients"]
            costof = recipes["large"]["cost"]
            ok, missing = machine.check_resources(ingredients)
            if not ok:
                print(f"Sorry there's not enough {missing}.")
                continue
            total = cashier.process_coins()
            if not cashier.transaction_result(total, costof):
                continue
            machine.make_sandwich("large", ingredients)
            print("medium sandwich is ready. Bon appetit!")

if __name__=="__main__":
    main()
