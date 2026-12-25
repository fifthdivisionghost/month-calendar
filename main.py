import month


def read_numbers(prompt, count):
    numbers = [int(word) for word in input(prompt).split()]
    if len(numbers) != count:
        raise ValueError(f"expected {count} numbers")
    return numbers


def main():
    while True:
        choice = input("\n1) Month  2) Day of the week  3) Days between  q) Quit: ").strip()
        try:
            if choice == "1":
                print()
                print(month.render(*read_numbers("Year and month: ", 2)))
            elif choice == "2":
                date = read_numbers("Year, month and day: ", 3)
                print(month.DAYS[month.weekday(*date)])
            elif choice == "3":
                first = read_numbers("From (year month day): ", 3)
                second = read_numbers("To   (year month day): ", 3)
                print(f"{month.days_between(first, second)} days")
            elif choice == "q":
                break
            else:
                print("Pick 1, 2, 3 or q.")
        except ValueError as error:
            print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
