# define function
def currencyExchange(USD, ISO):
  currency = ""
  converted = 0
  exRate = ""
  exR = 0
  if ISO == "EUR":
    currency = "Euros"
    exR = 0.914
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "JPY":
    currency = "Japanese Yen"
    exR = 159.56
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "GBP":
    currency = "British Pound Sterlings"
    exR = 0.7634
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "CNY":
    currency = "Chinese Renminbi/Yuan"
    exR = 6.6563
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "CHF":
    currency = "Swiss Francs"
    exR = 0.8361
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "AUD":
    currency = "Australian Dollars"
    exR = 1.5040
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "CAD":
    currency = "Canadian Dollars"
    exR = 1.4253
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "HKD":
    currency = "Hong Kong Dollar"
    exR = 7.8298
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "SGD":
    currency = "Singaporean Dollars"
    exR = 1.29
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  elif ISO == "INR":
    currency = "Indian Rupees"
    exR = 92.9955
    converted = float(USD * exR)
    exRate = f"1 USD = {exR} {ISO}"
  print(f"\nYou can find the amount of US dollars in {currency} by using the following equation: \n[the amount in {ISO}] =[the amount in USD] X [the exchange rate]\n")
  print(f"The exchange rate is the value of one currency expressed using the value of another. In our case, it is the value of {ISO} in terms of USD \nWe will be using the exchange rates as of Nov 28, 2026.")
  print(f"Your amount of US dollars ({USD} dollars) in {currency} is approximately {converted:.2f}, using the exchange rate of {exRate}.")

#CODE
print("Currency exchange is the process of utilizing an exchange rate to convert the value of one currency into its value in another.")
print("Below is a list of the top 10 most commonly traded currencies excluding USD.")
print("\nEuro (EUR) \nJapanese Yen (JPY) \nBritish Pound Sterling (GBP) \nChinese Renminbi/Yuan (CNY) \nSwiss Franc (CHF) \nAustralian Dollar (AUD) \nCanadian Dollar (CAD) \nHong Kong Dollar (HKD) \nSingapore Dollar(SGD) \nIndian Rupee (INR)")
usingC = int(input("\nDuring your vacation, will you be travelling to a country utilizing any of the following currencies? \nIf yes, type 1. If no, type 0. \nIf the country you are traveling to uses US currency, type 2:\n"))
if usingC == 0:
  print("Sorry, we can't calculate the converted currency for your destination.")
  example = int(input("Would you still like a demonstration of an exchange rate in action? If yes, type 1. If no, type 0: "))
  if example == 0:
    print("Alright, that's alright by me!")
  elif example == 1:
    USD = int(input("Okay, Lets use the Japanese Yen as our example. Please enter the amount of money in USD you plan on having on hand during your vacation: "))
    ISO = "JPY"
    currencyExchange(USD, ISO)

elif usingC == 2:
  print("Would you still like a demonstration of an exchange rate in action?")
  example = int(input("Would you still like a demonstration of an exchange rate in action? If yes, type 1. If no, type 0: "))
  if example == 0:
    print("Alright, that's alright by me!")
  elif example == 1:
    USD = int(input("Okay, Lets use the Japanese Yen as our example. Please enter the amount of money in USD you plan on having on hand during your vacation: "))
    ISO = "JPY"
    currencyExchange(USD, ISO)

elif usingC == 1:
  ISO = input("Great! Please let me know the ISO code for the country's currency (in CAPITAL LETTERS; it is in parenthesis next to the currency name above): ")
  USD = int(input("Please enter the amount of money in USD you plan on having on hand during your vacation:"))
  currencyExchange(USD, ISO)
