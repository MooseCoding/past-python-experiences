bill = input("What was your bill? ")
tip_perc = input("What's the tip percent? ")

bill = float(bill)
tip_perc = int(tip_perc)

tip = (tip_perc/100) * bill 
tot = tip + bill

print(f"Your total bill is ${tot} and you have to pay ${tip} in tip")

print()

age_y = input("What's your age in years? ")

age = int(age_y)

age_d = age * 365 

print(f"You're approximately {age_d} days old!")