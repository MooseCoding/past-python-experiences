sum_to_100 = 0

for i in range(1, 100):
    sum_to_100 = sum_to_100 + i 

print(f"The first 100 numbers summed are {sum_to_100}")

print()

password = "1234"
user_guess = ""

while user_guess != password:
    user_guess = input("Please enter your password: ")

print("Access granted")