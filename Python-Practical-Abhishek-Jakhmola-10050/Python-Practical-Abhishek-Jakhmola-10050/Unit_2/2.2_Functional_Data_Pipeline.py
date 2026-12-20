# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1: return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values: return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None: high = len(values) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if target < values[mid]: return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"

def record_operation():
    global operation_count
    operation_count += 1

def transform_pipeline(numbers):
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return non_negative, evens, discounted, squared

def main():
    while True:
        print("\\n1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Recursive binary search  5. Arguments and scope")
        print("6. Lambda/filter/map pipeline  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                n = int(input("How many Fibonacci terms? "))
                if not 0 <= n <= 20: raise ValueError("Enter a value from 0 to 20.")
                print([fibonacci(i) for i in range(n)])
                record_operation()
            elif choice == "2":
                n = int(input("Enter a non-negative integer (0-20): "))
                if not 0 <= n <= 20: raise ValueError("Enter a value from 0 to 20.")
                print("Factorial:", factorial(n))
                record_operation()
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
                record_operation()
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Value to find: "))
                print("Sorted list:", values)
                print("Index:", recursive_binary_search(values, target))
                record_operation()
            elif choice == "5":
                print(greet())  # default arguments
                print(greet(message="Hello", name="Abhishek"))  # keyword arguments
                local_note = "This variable is local to main()."
                print(local_note)
                record_operation()
                print("Global operation count:", operation_count)
            elif choice == "6":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean, evens, discounted, squared = transform_pipeline(values)
                print("Non-negative:", clean)
                print("Even values:", evens)
                print("10% discounted:", discounted)
                print("Squared:", squared)
                record_operation()
            elif choice == "0":
                print("Total operations executed:", operation_count)
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()
