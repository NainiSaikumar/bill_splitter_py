"""Bill Splitter for Groups
Splits total bill evenly or by custom percentages among people.
"""

def split_evenly(total, count):
    """Split bill evenly."""
    each = round(total / count, 2)
    return [each] * count


def split_by_percentage(total, names):
    """Split bill by custom percentages."""
    print("\nEnter percentage for each person (total should be 100%)")
    percents = []
    for name in names:
        while True:
            try:
                p = float(input(f"Enter {name}'s percentage: "))
                if not 0 <= p <= 100:
                    print("⚠️ Please enter a valid percentage between 0 and 100.")
                    continue
                percents.append(p)
                break
            except ValueError:
                print("⚠️ Invalid input. Please enter a number.")
    if sum(percents) != 100:
        print(f"\n⚠️ Total percentage = {sum(percents)}%. It must be 100%. Try again.\n")
        return None
    return [round(total * (p / 100), 2) for p in percents]


def main():
    print("=== Bill Splitter for Groups ===")

    while True:
        try:
            total = float(input("\nEnter total bill amount: ₹"))
            if total <= 0:
                print("⚠️ Bill must be greater than zero.")
                continue
        except ValueError:
            print("⚠️ Please enter a valid number.")
            continue

        try:
            count = int(input("Enter number of people: "))
            if count <= 0:
                print("⚠️ Number of people must be greater than zero.")
                continue
        except ValueError:
            print("⚠️ Please enter a valid integer.")
            continue

        names = [input(f"Enter name of person {i+1}: ") or f"Person {i+1}" for i in range(count)]

        print("\nChoose split type:")
        print("1. Even Split")
        print("2. Custom Percentage Split")

        choice = input("Enter choice (1 or 2): ").strip()

        if choice == "1":
            result = split_evenly(total, count)
        elif choice == "2":
            result = split_by_percentage(total, names)
            if result is None:
                continue
        else:
            print("⚠️ Invalid choice, try again.")
            continue

        print("\n--- Bill Split Summary ---")
        for name, amount in zip(names, result):
            print(f"{name}: ₹{amount}")
        print(f"\nTotal: ₹{round(sum(result), 2)}")

        again = input("\nDo you want to split another bill? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for using Bill Splitter 💸")
            break


if __name__ == "__main__":
    main()
