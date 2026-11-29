# will update and comment on Sunday as needed - joel
def SavingsPlanLog(saving_period, savings_goal, TotalExpns):
  totalsaved = 0
  next_week = 0
  next_week_goal = savings_goal
  for i in range (1, saving_period + 1):
    current_goal = savings_goal
    if i == next_week:
      current_goal = next_week_goal

    weekly_saved = int(input(f"How much did you save for week {i}? "))
    totalsaved += weekly_saved
    print(f"Total amount saved by week {i}: {totalsaved}")

    if weekly_saved != current_goal:
      amount_missed = current_goal - weekly_saved
      print(f"Amount missed for week {i}: {amount_missed}")
      anomalyinput = input("How would you like to make up for the anomaly? Type\n1 to make it up next week\n2 to make it up over time\n")
      if anomalyinput == "1":
        next_week_goal = savings_goal + amount_missed
        next_week = i + 1
        print(f"You should save {next_week_goal} next week.")
      elif anomalyinput == "2":
        remaining_weeks = saving_period - i
        if remaining_weeks > 0:
          TotalExpns += amount_missed
          savings_goal = TotalExpns / remaining_weeks
          next_week = 0
          next_week_goal = savings_goal
          print(f"Your new weekly savings goal is {savings_goal}.")
        else:
            print("No weeks remaining")
