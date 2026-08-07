light = input("What's the traffic light color? ")

if light == "red":
    print("Stop")
elif light == "yellow":
    print("Caution")
elif light == "green":
    print("Go")
else:
    print("Please enter a valid input")

number = input("Enter a number? ")

n = int(number)

is_even = False
is_positive = False

if n >= 0:
    is_positive = False 
else:
    is_positive = True

if n % 2 == 0:
    is_even = True
else:
    is_even = False 

print(f"{n} is (postive, even): {is_positive, is_even}")