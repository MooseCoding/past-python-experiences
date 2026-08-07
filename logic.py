has_id = True
is_not_18 = False
has_ticket = False
is_crew = False 

# Note I truncated this to be more like focused on logic only as opposed to inputs and stuff
can_attend_concert = (has_id and has_ticket and not is_not_18) or is_crew

print(f"Can attend concert: {can_attend_concert}")

print()

year = 10

is_leap_year = year % 4 == 0 and not year % 100 == 0 and not year % 400 == 0

print(f"{year} CE is a leap year? {is_leap_year}")