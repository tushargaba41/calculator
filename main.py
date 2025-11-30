from typing import List


def add(nums: List[float]) -> float:
    return sum(nums)


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(nums: List[float]) -> float:
    result = 1.0
    for n in nums:
        result *= n
    return result


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def to_float_list(parts: List[str]) -> List[float]:
    return [float(x) for x in parts]


def print_menu():
    print("\n--- Simple Calculator ")
    print("1) Add (multiple numbers)")
    print("2) Subtract (a - b)")
    print("3) Multiply (multiple numbers)")
    print("4) Divide (a / b)")
    print("5) Exit")


def main():
    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            s = input("Enter numbers separated by spaces: ").strip().split()
            try:
                nums = to_float_list(s)
                print("Result:", add(nums))
            except ValueError:
                print("Invalid input. Enter numeric values only.")
        elif choice == "2":
            a = input("Enter a: ").strip()
            b = input("Enter b: ").strip()
            try:
                print("Result:", subtract(float(a), float(b)))
            except ValueError:
                print("Invalid input. Enter numeric values only.")
        elif choice == "3":
            s = input("Enter numbers separated by spaces: ").strip().split()
            try:
                nums = to_float_list(s)
                print("Result:", multiply(nums))
            except ValueError:
                print("Invalid input. Enter numeric values only.")
        elif choice == "4":
            a = input("Enter a: ").strip()
            b = input("Enter b: ").strip()
            try:
                res = divide(float(a), float(b))
                print("Result:", res)
            except ValueError:
                print("Invalid input. Enter numeric values only.")
            except ZeroDivisionError as e:
                print(e)
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Please choose a valid option (1-5).")


if __name__ == "__main__":
    main()
