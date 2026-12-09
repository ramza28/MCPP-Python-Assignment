import mymath

while True:
    print("\n----- MATH MODULE -----")
    print("1. Factorial")
    print("2. Prime Number")
    print("3. Reverse Number")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 4:
        print("Program exited.")
        break

    elif choice == 1:
        n = int(input("Enter a number: "))
        print("Factorial =", mymath.factorial(n))

    elif choice == 2:
        n = int(input("Enter a number: "))

        if mymath.is_prime(n):
            print(n, "is a Prime Number")
        else:
            print(n, "is not a Prime Number")

    elif choice == 3:
        n = int(input("Enter a number: "))
        print("Reverse Number =", mymath.reverse_number(n))

    else:
        print("Invalid choice!")