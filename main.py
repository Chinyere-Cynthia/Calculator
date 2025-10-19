# # CALCULATOR

instruction = {
"1": "Add",
"2": "Subtract",
"3": "Multiply",
"4": "Divide",
"5": "Break"
}

print("Welcome to the Calculator!")
for key, value in instruction.items():
    print(f"{key}. {value}")

current_total = int(input("Enter your starting number: "))

def Add_num(total):
    number = int(input("Enter number to add: "))
    total += number
    print(f"Current total: {total}")
    return total

def Subtract_num(total):
    number = int(input("Enter number to subtract: "))
    total -= number
    print(f"Current total: {total}")
    return total

def Multiply_num(total):
    number = int(input("Enter number to multiply by: "))
    total *= number
    print(f"Current total: {total}")
    return total

def Divide_num(total):
    number = int(input("Enter number to divide by: "))
    if number == 0:
        print("Error: Division by zero is not allowed.")
    else:
        total /= number
        print(f"Current total: {total}")
    return total


while True:
    command = input("What would you love to do: ")

    if command == "1":
        current_total = Add_num(current_total)
    elif command == "2":
        current_total = Subtract_num(current_total)
    elif command == "3":
        current_total = Multiply_num(current_total)
    elif command == "4":
        current_total = Divide_num(current_total)
    elif command == "5":
        print(f"Final total: {current_total}")
        break
    else:
        print("Invalid option. Please try again.")
