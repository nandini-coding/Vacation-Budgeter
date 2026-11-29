
# This is where the function VacationBudget() is defined.

from ast import While

def VacationBudget ():
    # first add all costs

    TotalExpns = flightCosts + lodgingCosts + foodCosts + tourismCosts + souvenirCosts

    # Now ask the user if they want backup cash
    # If yes then ask what percentage
    bckupcash = 0
    backup = False
    print ("Would you like to add an emergency fund to your total budget? n/This may be useful in case of an emergency")
    # A bit of answer checking. the function wont accept anything but yes or no, otherwise it will ask again
    while backup == False:
        response = input("Please enter yes or no: ")
        if response.lower() == "yes":
            percentage = float(input("Enter what percentage of your total budget you would like to add to your backup fund: "))
            bckupcash = TotalExpns * (percentage / 100)
            backup = True
        elif response.lower() == "no":
            break
        else:
            print("Not a valid answer.")

    #Add the backup cash to the total cost
    #Put an if statement and print the new total cost and the extra savings amount
    TotalExpns += bckupcash
    print("The final budget for your vacation to " + country + " is: $" + str(TotalExpns))
    if backup == True:
        print("The emergency funds amount is: $"+ str(bckupcash))
    #now return the total cost and backup cash
    return TotalExpns, bckupcash
