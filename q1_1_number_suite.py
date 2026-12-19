# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=1):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)  # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def prime_factors_and_check(n):
    factors, temp, d = [], n, 2
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    is_prime = n > 1 and factors == [n]
    print(f"  Prime factors of {n}: {factors if n > 1 else 'none'}")
    print(f"  {n} is {'a prime' if is_prime else 'not a prime'} number.")


def armstrong_and_palindrome(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  {n} is {'an Armstrong' if total == n else 'not an Armstrong'} number.")
    print(f"  {n} is {'a Palindrome' if digits == digits[::-1] else 'not a Palindrome'}.")


def gcd_lcm(a, b):
    x, y = a, b
    while y:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def pyramid(rows):
    for i in range(1, rows + 1):
        for _ in range(rows - i):
            print(" ", end=" ")
        for j in range(1, i + 1):
            print(j, end=" ")
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice, try again.")
            continue  # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break  # exit the menu
        elif choice == "1":
            prime_factors_and_check(read_int("Enter a number (>=1): "))
        elif choice == "2":
            armstrong_and_palindrome(read_int("Enter a number (>=1): "))
        elif choice == "3":
            a = read_int("Enter first number: ")
            b = read_int("Enter second number: ")
            gcd_lcm(a, b)
        elif choice == "4":
            pyramid(read_int("Enter number of rows: "))
        elif choice == "5":
            pass  # placeholder for a future feature


if __name__ == "__main__":
    main()
