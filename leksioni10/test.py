#Two types of errors: not a number, division by 0

try:
    numerator = float(input("Enter a number: "))
    denominator = float(input("Enter a dominator"))
    quotient = numerator / denominator
    print(f"The quotient is {quotient}")
except ValueError:
    print("Invalid input. Please enter a number.")
except ZeroDivisionError:
    print("You cannot divide by zero, try again!")
