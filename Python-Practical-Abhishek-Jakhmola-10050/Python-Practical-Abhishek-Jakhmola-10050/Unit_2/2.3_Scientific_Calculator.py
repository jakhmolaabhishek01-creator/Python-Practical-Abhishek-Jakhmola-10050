# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(choice, value, second=None):
    if choice == "1": return value + second
    if choice == "2": return value - second
    if choice == "3": return value * second
    if choice == "4":
        if second == 0: raise ZeroDivisionError("Cannot divide by zero.")
        return value / second
    if choice == "5": return math.pow(value, second)
    if choice == "6":
        if value < 0: raise NegativeSqrtError("Square root requires a non-negative number.")
        return math.sqrt(value)
    if choice == "7":
        if value <= 0: raise ValueError("Logarithm requires a positive number.")
        return math.log(value)
    if choice == "8": return math.sin(math.radians(value))
    if choice == "9": return math.cos(math.radians(value))
    if choice == "10": return math.tan(math.radians(value))
    raise ValueError("Unknown menu choice.")

def main():
    menu = ("1 Add", "2 Subtract", "3 Multiply", "4 Divide", "5 Power",
            "6 Square root", "7 Natural logarithm", "8 Sine (degrees)",
            "9 Cosine (degrees)", "10 Tangent (degrees)", "0 Exit")
    while True:
        print("\\nSCIENTIFIC CALCULATOR")
        print(" | ".join(menu))
        choice = input("Choose operation: ").strip()
        if choice == "0":
            print("Calculation history:", history)
            break
        try:
            if choice not in {str(i) for i in range(1, 11)}:
                raise ValueError("Choose a menu option from 1 to 10.")
            first = float(input("Enter first value: "))
            second = float(input("Enter second value: ")) if choice in {"1", "2", "3", "4", "5"} else None
            result = calculate(choice, first, second)
        except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
            print("Calculation error:", error)
        else:
            print("Result:", result)
            history.append({"operation": choice, "input": (first, second), "result": result})
        finally:
            print("Audit status: calculation attempt completed.")

if __name__ == "__main__":
    main()
