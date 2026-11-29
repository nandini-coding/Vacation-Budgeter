def conclusions():
  # Case 1: user has either met or exceeded their goal
  if totalsaved >= budgetleft:
    print("Congratulations! You have successfully met your vacation budgeting goal.")
  # Case 2: user has not met their goal. The function now checks for possible covered expenses, in the order of importance shown below.
  else:
    print("You have not met your vacation budgeting goal. Here are the expenses, if any, that can still be covered.")
    remainingbudget = totalsaved

    # For each expense, check if the remaining budget can cover it, then subtract it from the budget to move to the next expense.
    if remainingbudget >= flightCosts:
      print("You have enough money for your flight.")
      remainingbudget -= flightCosts
    else:
      print("You do not have enough money for your flight.")

    if remainingbudget >= lodgingCosts:
      print("You have enough money for lodging.")
      remainingbudget -= lodgingCosts
    else:
      print("You do not have enough money for lodging.")

    if remainingbudget >= foodCosts:
      print("You have enough money for food.")
      remainingbudget -= foodCosts
    else:
      print("You do not have enough money for food.")

    if remainingbudget >= tourismCosts:
      print("You have enough money for tourism.")
      remainingbudget -= tourismCosts
    else:
      print("You do not have enough money for tourism.")

    if remainingbudget >= souvenirCosts:
      print("You have enough money for souvenirs.")
      remainingbudget -= souvenirCosts
    else:
      print("You do not have enough money for souvenirs.")

    if remainingbudget >= bckupcash:
      print("You have enough money for backup cash.")
      remainingbudget -= bckupcash
    else:
      print("You do not have enough money for backup cash.")
  
  print("We wish you the best for your vacation!")
    
