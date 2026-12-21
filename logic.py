
while True:

    print("\n========== LOGIC BOX ==========")
    print("1. Pattern Generator")
    print("2. Number Analyzer")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        print("\n--- RIGHT-ANGLED TRIANGLE ---")

        rows = int(input("Enter number of rows: "))

        if rows <= 0:

            print("Invalid row count!")
            print("Pattern generation stopped.")

            break

        else:

            for i in range(1, rows + 1):

                for j in range(1, i + 1):

                    print("*", end=" ")

                print()

    elif choice == 2:

        print("\n--- NUMBER ANALYZER ---")

        start = int(input("Enter starting number: "))
        end = int(input("Enter ending number: "))

        if start > end:

            print("Invalid range! Start must be smaller than end.")

        else:

            total = 0

            print("\nNumber Analysis:")

            for number in range(start, end + 1):

                if number % 2 == 0:

                    print("Number", number, "is the even")

                else:

                    print("Number", number, "is the odd")

                if number == 0:

                    pass

                total = total + number

            print("\nSum of all numbers:", total)

    elif choice == 3:

        print("\nThank you for using LOGIC BOX!")
        break

    else:

        print("Invalid choice! Please try again.")
