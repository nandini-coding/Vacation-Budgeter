# Here are all of the Functions that will be used in this program
# The program really starts executing on line 283
# collects data for vacation budget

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
  flightCosts = int(input("Enter estimated flight costs: $"))
  lodgingCosts = int(input("Enter estimated lodging costs: $"))
  foodCosts = int(input("Enter estimated food costs: $"))
  tourismCosts = int(input("Enter estimated tourism costs: $"))
  souvenirCosts = int(input("Enter estimated souvenir costs: $"))
  return {"destination": destination, "flight": flightCosts, "lodging": lodgingCosts, "food": foodCosts, "tourism": tourismCosts, "souvenirs": souvenirCosts}

# calculates vacation budget

from ast import While

def VacationBudget (destination, flightCosts, lodgingCosts, foodCosts, tourismCosts, souvenirCosts):
    # first add all costs

    TotalExpns = flightCosts + lodgingCosts + foodCosts + tourismCosts + souvenirCosts

    # Now ask the user if they want backup cash
    # If yes then ask what percentage
    bckupcash = 0
    backup = False
    print ("Would you like to add an emergency fund to your total budget?\nThis may be useful in case of an emergency")
    # A bit of answer checking. the function wont accept anything but yes or no, otherwise it will ask again
    while backup == False:
        response = input("Please enter yes or no: ")
        if response.lower() == "yes":
            bckupcash = int(input("Enter the amount of funds you would like to add to your backup fund: $"))
            backup = True
        elif response.lower() == "no":
            break
        else:
            print("Not a valid answer.")

    #Add the backup cash to the total cost
    #Put an if statement and print the new total cost and the extra savings amount
    TotalExpns += bckupcash
    print(f"The final budget for your vacation to {destination} is: ${TotalExpns}")
    if backup == True:
        print(f"The emergency funds amount is ${bckupcash}")
    # create a text file storing the budgeting information
    with open("VacationBudgeter.txt", "w") as file:
      file.write(f"This is your budget and costs for your vacation to {destination}.\n")
      file.write(f"Flight costs: ${flightCosts}\n")
      file.write(f"Lodging costs: ${lodgingCosts}\n")
      file.write(f"Food costs: ${foodCosts}\n")
      file.write(f"Tourism costs: ${tourismCosts}\n")
      file.write(f"Souvenir costs: ${souvenirCosts}\n")
      file.write(f"Total budget: ${TotalExpns}\n")
      file.write(f"Emergency funds: ${bckupcash}\n")
    #now return the total cost and backup cash
    return TotalExpns, bckupcash

# creates a plan for reaching budget

def SavingsPlan(budget):
    # First ask if the user wants to use any prexisting savings for their budget
    # Then take that away from the total budget
    savedmoney = 0
    while True:
        urmoney = int(input("Do you have any extra savings you wish to put towards your vacation savings?\nEnter 1 if yes, enter 2 if no "))
        if urmoney == 1 or urmoney == 2:
            if urmoney == 1:
                savedmoney = int(input("How much will you put towards your savings now? "))
            break

    # This budget wont take anything but a yes or no, repeating if recieving anything else
    
    budgetleft = budget - savedmoney
    print(f"\nYou have saved ${savedmoney} so far\nYou have ${budgetleft} left\n")
    
    # Ask for the weekly income and taxes/ bills
    wklyincome = int(input("Total Weekly Income: "))
    wklybills = int(input("Total Weekly Bills: "))
    # Ask about the saving time
    totalwks = int(input("For how many weeks will you be saving? "))
    # now with all the given information, there will be a loop in order to figure out an optimal savings plan
    
    while True:
    # The amount of money a person is left with after bills
        
        netincome = int(wklyincome) - int(wklybills)
    # How much a person would have to save to reach savings plan
        
        wlkysav = int(budgetleft) // int(totalwks)
    # Now figure out if that is reasonable
        
        if wlkysav <= netincome:
            print("\nThis is a reasonable plan\n")
            break
        else:
            print("\nThis plan is not viable. You can either:\nReconsider your savings time\nPut more money towards your budget\n")
            totalwks = int(input("For how many weeks will you be saving? "))
            answer = int(input ("Will you add more money towards your savings now? Enter 1 if yes or 2 if no\n"))
            if answer == 1:
                budgetleft -= int(input("How much would you like to put towards your savings? "))
            elif answer == 2:
                continue
            else:
                print("Invalid input. Please enter 1 or 2")
              

    # BTW I'm adding a lot of loops to get as little error messages as possible
    # The function above will only break when the savings plan is actually feasible for the user

    print(f"You will be saving for {totalwks} weeks\nYou should save ${wlkysav} per week to reach your budget goal of ${budget}\nYou have ${budgetleft} left to reach your goal\n")
    return totalwks, wlkysav, budgetleft

# logs each week of the plan

def SavingsPlanLog(totalwks, wklysav, budgetleft):
  # Initialize variables
  totalsaved = 0
  next_week = 0
  unsaved_budget = budgetleft
  next_week_goal = wklysav
  # Loop through the number of weeks in the saving period
  for i in range (1, totalwks + 1):
    current_goal = wklysav
    # Condition for if a user makes up a difference the following week (detailed further on)
    if i == next_week:
      current_goal = next_week_goal

    weekly_saved = int(input(f"How much did you save for week {i}? $"))
    totalsaved += weekly_saved
    unsaved_budget -= weekly_saved
    print(f"Total amount saved by week {i}: ${totalsaved}")
    print(f"Amount left to save: ${unsaved_budget}")

    # Manage differences - saving too little / too much is treated the same way
    if weekly_saved != current_goal:
      amount_missed = current_goal - weekly_saved
      print(f"Amount missed for week {i}: ${amount_missed}")
      anomalyinput = input("How would you like to make up for the anomaly? Type\n1 to make it up next week\n2 to make it up over time\n")
      while anomalyinput != "1" and anomalyinput != "2":
        anomalyinput = input("Invalid input. Please enter 1 or 2\n")
      if anomalyinput == "1":
        next_week_goal = wklysav + amount_missed
        next_week = i + 1
        # This is needed to trigger the condition introduced in line 10
        print(f"You should save ${next_week_goal} next week. Afterwards, you may continue saving ${wklysav} per week.")
      elif anomalyinput == "2":
        remaining_weeks = totalwks - i
        if remaining_weeks > 0:
          # Redistribute the remaining budget evenly over the remaining weeks
          wklysav = int(unsaved_budget / remaining_weeks)
          next_week = i + 1
          next_week_goal = wklysav
          print(f"Your new weekly savings goal is ${wklysav}.")
        else:
            print("No weeks remaining")
            # That is, the user has reached the end of the saving period
  return totalsaved, budgetleft

# executes when plan is reached

def conclusions(totalsaved, budgetleft, flightCosts, lodgingCosts, foodCosts, tourismCosts, souvenirCosts, bckupcash):
  # Case 1: user has either met or exceeded their goal
  if totalsaved >= budgetleft:
    print("\nCongratulations! You have successfully met your vacation budgeting goal.")
  # Case 2: user has not met their goal. The function now checks for possible covered expenses, in the order of importance shown below.
  else:
    print("\nYou have not met your vacation budgeting goal. Here are the expenses, if any, that can still be covered.\n")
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
  
  print("We wish you the best for your vacation!\n")
    
# Stretch goal: shows the user the currency exchange between different countries

# Define function
def currencyExchange(USD, ISO):
  currency = ""
  converted = 0
  exRate = ""
  exR = 0
  # Define variables currency and exR according to ISO
  if ISO == "EUR":
    currency = "Euros"
    exR = 0.914
  elif ISO == "JPY":
    currency = "Japanese Yen"
    exR = 159.56
  elif ISO == "GBP":
    currency = "British Pound Sterlings"
    exR = 0.7634
  elif ISO == "CNY":
    currency = "Chinese Renminbi/Yuan"
    exR = 6.6563
  elif ISO == "CHF":
    currency = "Swiss Francs"
    exR = 0.8361
  elif ISO == "AUD":
    currency = "Australian Dollars"
    exR = 1.5040
  elif ISO == "CAD":
    currency = "Canadian Dollars"
    exR = 1.4253
  elif ISO == "HKD":
    currency = "Hong Kong Dollar"
    exR = 7.8298
  elif ISO == "SGD":
    currency = "Singaporean Dollars"
    exR = 1.29
  elif ISO == "INR":
    currency = "Indian Rupees"
    exR = 92.9955
  # Convert USD to ISO & format exchange rate
  converted = float(USD * exR)
  exRate = f"1 USD = {exR} {ISO}"
  # Explaination and Conclusion
  print(f"\nYou can find the amount of US dollars in {currency} by using the following equation: \n[the amount in {ISO}] =[the amount in USD] X [the exchange rate]\n")
  print(f"The exchange rate is the value of one currency expressed using the value of another. In our case, it is the value of {ISO} in terms of USD \nWe will be using the exchange rates as of Nov 28, 2026.")
  print(f"Your amount of US dollars ({USD} dollars) in {currency} is approximately {converted:.2f}, using the exchange rate of {exRate}.")

# A function to execute Currency Exchange
def StartCurrencyExch():
    #Introduce Currency Exchange/ List of currencies that this program can convert
    print("\nCurrency exchange is the process of utilizing an exchange rate to convert the value of one currency into its value in another.")
    print("Below is a list of the top 10 most commonly traded currencies excluding USD.")
    print("\nEuro (EUR) \nJapanese Yen (JPY) \nBritish Pound Sterling (GBP) \nChinese Renminbi/Yuan (CNY) \nSwiss Franc (CHF) \nAustralian Dollar (AUD) \nCanadian Dollar (CAD) \nHong Kong Dollar (HKD) \nSingapore Dollar(SGD) \nIndian Rupee (INR)")
    usingC = int(input("\nDuring your vacation, will you be travelling to a country utilizing any of the following currencies? \nIf yes, type 1. If no, type 0. \nIf the country you are traveling to uses US currency, type 2:\n"))
    # If the user is NOT traveling to somewhere that uses the above currencies
    if usingC == 0:
        print("Sorry, we can't calculate the converted currency for your destination.")
        example = int(input("Would you still like a demonstration of an exchange rate in action? If yes, type 1. If no, type 0: "))
    # User DOES NOT want an example
        if example == 0:
            print("Okay, that's alright by me!")
    #User DOES want an example
        elif example == 1:
            USD = int(input("Okay, lets use the Japanese Yen as our example. Please enter the amount of money in USD you plan on having on hand during your vacation: "))
            ISO = "JPY"
            currencyExchange(USD, ISO)
    # If the user is traveling somewhere that uses US Dollars
    elif usingC == 2:
        print("Would you still like a demonstration of an exchange rate in action?")
        example = int(input("Would you still like a demonstration of an exchange rate in action? If yes, type 1. If no, type 0: "))
    # User DOES NOT want an example
        if example == 0:
            print("Okay, that's alright by me!")
    # User DOES want an example
        if example == 1:
            USD = int(input("Okay, let's use the Japanese Yen as our example. Please enter the amount of money in USD you plan on having on hand during your vacation: "))
            ISO = "JPY"
            currencyExchange(USD, ISO)
    #If the user is traveling somewhere that DOES use any of the above currencies
    elif usingC == 1:
        ISO = input("Great! Please let me know the ISO code for the country's currency (in CAPITAL LETTERS; it is in parentheses next to the currency name above): ")
        USD = int(input("Please enter the amount of money in USD you plan on having on hand during your vacation: $"))
        currencyExchange(USD, ISO)

# Main code
startcode = int(input("Welcome to the Vacation Budgeter.\nTo get started, enter 1.\nTo exit, enter 0\n"))

if startcode == 0:
    print("Ok, we'll see you next time.")
elif startcode == 1:
    print("\nOk, please enter the destination of your vacation\nThen, enter the estimated costs for each of the following:\n Flight Costs\n Lodging Costs\n Food Costs\n Tourism Costs\n Souvenir Costs\n")
    vacatInfo = vacaInformation()

    destChoice = vacatInfo["destination"]
    flight1 = vacatInfo["flight"]
    lodging2 = vacatInfo["lodging"]
    food3 = vacatInfo["food"]
    tourism4 = vacatInfo["tourism"]
    souvenir5 = vacatInfo["souvenirs"]

    completebudg = VacationBudget(destChoice, flight1, lodging2, food3, tourism4, souvenir5)
    TotalBudget = completebudg[0]
    UserBackup = completebudg[1]

    print(f"\nYou have created your budget goal of ${TotalBudget}.\nNow, using this information we can create a plan for reaching your budget goal!\n")

    BudgPlanAllInfo = SavingsPlan(TotalBudget)

    #Budget and Plan to reach budget created
    #Now the program will focus on helping the user reach their goal

    Weeks = BudgPlanAllInfo[0]
    TSavings = BudgPlanAllInfo[1]
    UserBudgetLeft = BudgPlanAllInfo[2]

    UserWeeklySavingsInfo = SavingsPlanLog(Weeks, TSavings, UserBudgetLeft)

    UserTotalSav = UserWeeklySavingsInfo[0]

    conclusions(UserTotalSav, UserBudgetLeft, flight1, lodging2, food3, tourism4, souvenir5, UserBackup)

# After the execution of the main code, stretch goal code is executed

while True:
    UserAnswer = int(input("\nWould you view information on currency exchange?\nEnter 1 if yes, 2 if no\n"))
    if UserAnswer == 2:
        print("Ok")
        break
    elif UserAnswer == 1:
        StartCurrencyExch()
        break
    else:
       print("\n That is not a valid input. Please try again.")

print("\nThank you for using Vacation Budgeter!")
