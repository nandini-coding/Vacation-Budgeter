def SavingsPlanLog(totalwks, wklysav, budgetleft):
  # Initialize variables
  totalsaved = 0
  next_week = 0
  next_week_goal = wklysav
  # Loop through the number of weeks in the saving period
  for i in range (1, totalwks + 1):
    current_goal = wklysav
    # Condition for if a user makes up a difference the following week (detailed further on)
    if i == next_week:
      current_goal = next_week_goal

    weekly_saved = int(input(f"How much did you save for week {i}? "))
    totalsaved += weekly_saved
    print(f"Total amount saved by week {i}: {totalsaved}")

    # Manage differences - saving too little / too much is treated the same way
    if weekly_saved != current_goal:
      amount_missed = current_goal - weekly_saved
      print(f"Amount missed for week {i}: {amount_missed}")
      anomalyinput = input("How would you like to make up for the anomaly? Type\n1 to make it up next week\n2 to make it up over time\n")
      if anomalyinput == "1":
        next_week_goal = wklysav + amount_missed
        next_week = i + 1
        # This is needed to trigger the condition introduced in line 10
        print(f"You should save {next_week_goal} next week.")
      elif anomalyinput == "2":
        remaining_weeks = totalwks - i
        if remaining_weeks > 0:
          # Redistribute the remaining budget evenly over the remaining weeks
          budgetleft += amount_missed
          wklysav = budgetleft / remaining_weeks
          next_week = 0
          next_week_goal = wklysav
          print(f"Your new weekly savings goal is {wklysav}.")
        else:
            print("No weeks remaining")
            # That is, the user has reached the end of the saving period
  return totalsaved, budgetleft
