from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

def main():
    drinks_menu = Menu()
    machine = CoffeeMaker()
    money_machine = MoneyMachine()
    machine_on = True
    while machine_on:
        order = input(f"What would you like ({drinks_menu.get_items()})? ")
        if order == "report":
            machine.report()
            money_machine.report()
        elif order == "off":
            machine_on = False
        else:
            try:
                drink = drinks_menu.find_drink(order)
                # Check if there's enough supplies:
                if machine.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
                    machine.make_coffee(drink)
            except AttributeError:
                continue

main()