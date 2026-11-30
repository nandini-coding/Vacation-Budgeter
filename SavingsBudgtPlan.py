
# This is going to be where the budget plan is going to be created
# The plan is to return the number of weeks, number of savings per week (hypothetically), and the money left to save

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
            answer = int(input ("Will you add more money towards your savings now? Enter 1 if yes "))
            if answer == 1:
                budgetleft -= int(input("How much would you like to put towards your savings? "))

    # BTW I'm adding a lot of loops to get as little error messages as possible
    # The function above will only break when the savings plan is actually feasible for the user

    print(f"You will be saving for {totalwks} weeks\nYou should save ${wlkysav} per week to reach your budget goal of ${budget}\n You have ${budgetleft} left to reach your goal")
    return totalwks, wlkysav, budgetleft
