# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

total_operations = 0  # global variable tracking operations executed


def track():
    """Demonstrates global scope: updates the module-level counter."""
    global total_operations
    total_operations += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"  # local variable
    return local_msg


def scope_demo():
    x = "local x"
    print("  Inside function  :", x)
    print("  Global operations:", total_operations)


# ---------- (c) Lambda / filter / map pipeline ----------
def pipeline(data, discount_pct=10):
    track()
    non_negative = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * (1 - discount_pct / 100), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return non_negative, evens, discounted, squared


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Please enter a valid integer.")


def read_list(prompt):
    while True:
        try:
            return [int(x) for x in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("  Enter integers only, separated by spaces.")


def main():
    while True:
        print("\n===== FUNCTIONAL DATA PIPELINE & RECURSIVE TOOLKIT =====")
        print("1. Fibonacci series\n2. Factorial\n3. Recursive list sum\n4. Recursive binary search")
        print("5. Default/keyword arguments & scope demo\n6. Lambda-Filter-Map pipeline")
        print("7. Show total operations\n0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            n = read_int("How many terms? ")
            print("  Series:", [fibonacci(i) for i in range(n)])
        elif ch == "2":
            n = read_int("Enter n: ")
            print(f"  {n}! = {factorial(n)}" if n >= 0 else "  Factorial undefined for negatives.")
        elif ch == "3":
            print("  Sum =", list_sum(read_list("Enter numbers: ")))
        elif ch == "4":
            lst = sorted(read_list("Enter numbers: "))
            target = read_int("Search for: ")
            idx = binary_search(lst, target)
            print(f"  Sorted list: {lst}")
            print(f"  Found at index {idx}" if idx != -1 else "  Not found.")
        elif ch == "5":
            print(" ", greet("Asha"))
            print(" ", greet("Asha", "Namaste"))
            print(" ", greet(punctuation="...", name="Ravi", greeting="Hi"))
            scope_demo()
        elif ch == "6":
            data = read_list("Enter numbers (include negatives): ")
            nn, ev, disc, sq = pipeline(data)
            print("  Negatives removed :", nn)
            print("  Even numbers      :", ev)
            print("  10% discounted    :", disc)
            print("  Squared           :", sq)
        elif ch == "7":
            print("  Total operations executed so far:", total_operations)
        elif ch == "0":
            print("Total operations this session:", total_operations)
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
