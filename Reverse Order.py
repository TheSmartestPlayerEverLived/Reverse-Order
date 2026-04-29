# Program to reverse the digits given by a user using While Loop

# Get input from user
number = int(input("Enter a number: "))

# Store the original number
original = number

# Handle negative numbers
is_negative = number < 0
number = abs(number)

# Reverse the number using while loop
reversed_number = 0
while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number = number // 10

# Apply negative sign if original was negative
if is_negative:
    reversed_number = -reversed_number

# Display the result
print(f"Original number: {original}")
print(f"Reversed number: {reversed_number}")
