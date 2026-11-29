def vacaInformation():
  country = input("Enter your destination country: ")
  duration = int(input("Enter your vacation duration in days: "))

  flightCost = float(input("Enter your estimated flight costs: "))
  lodgingCost = float(input("Enter your estimated lodging costs: "))
  foodCost = float(input("Enter your estimated food costs: "))
  tourismCost = float(input("Enter your estimated tourism costs: "))
  souvCost = float(input("Enter your estimated souvenir costs: "))
  
  return country, flightCost, lodgingCost, foodCost, tourismCost, souvCost
