"""Ask the user to enter their destination country
Ask the user to enter their vacation duration
Ask the user to enter their estimated flight costs
Ask the user to enter their estimated lodging costs
Ask the user to enter their estimated food costs
Ask the user to enter their estimated tourism costs
Ask the user to enter their estimated souvenir costs
MetBudgetGoal is False """
def vacaInformation():
  destination = input("Enter destination: ")
  flightCosts = input("Enter estimated flight costs: ")
  lodgingCosts = input("Enter estimated lodging costs: ")
  foodCosts = input("Enter estimated food costs: ")
  tourismCosts = input("Enter estimated tourism costs: ")
  souvenirCosts = input("Enter estimated souvinir costs: ")
  MetBudgetGoal = False
  return destination, flightCosts, lodgingCosts, foodCosts, tourismCosts, souvenirCosts, MetBudgetGoal
