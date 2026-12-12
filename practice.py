def lift_start():
    print("Welcome to Python Lift")


def get_current_floor():
    current_floor = 0
    return current_floor


def passenger_entry():
    answer = input("Do you want to enter the lift? (yes/no): ")

    if answer == "yes":
        return True
    else:
        return False


def select_floor():
    floor = int(input("Enter your floor (0-5): "))
    return floor


def move_lift(current_floor, selected_floor):
    print("Lift is moving...")
    current_floor = selected_floor
    print("Lift reached Floor:", current_floor)
    return current_floor


def exit_lift():
    print("Thank you for using this lift!")


# Main Program

lift_start()

current_floor = get_current_floor()
print("Current Floor:", current_floor)

if passenger_entry():
    selected_floor = select_floor()
    current_floor = move_lift(current_floor, selected_floor)
    exit_lift()
else:
    print("No passenger entered the lift.")
    exit_lift()
