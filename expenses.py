import csv


def add_expense(category, amount):
    with open("expenses.csv", "a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([category, amount])


def read_expenses():
    result = []
    try:
        with open("expenses.csv", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                result.append(row)
    except FileNotFoundError:
        pass
    return result


def get_total(expenses):
    total = 0
    for row in expenses:
        total += int(row[1])
    return total


def ask_number(text):
    while True:
        try:
            number = int(input(text))
            if number > 0:
                return number
            else:
                print("The number must be greater than zero")
        except ValueError:
            print("Please enter a whole number")


def get_by_category(expenses):
    result = {}
    for row in expenses:
        category = row[0]
        amount = int(row[1])
        result[category] = result.get(category, 0) + amount
    return result


def big(expenses):
    max_amount = 0
    max_category = ""
    for row in expenses:
        category = row[0]
        amount = int(row[1])
        if amount > max_amount:
            max_amount = amount
            max_category = category
    return [max_category, max_amount]


def count_expenses(expenses, category):
    result = 0
    for row in expenses:
        if row[0] == category:
            result += 1
    return result


while True:
    start = input("Command (1-add, 2-list, 3-total, 4-stop, 5-max, 6-count): ")
    if start == "1":
        category = input("Category: ")
        amount = ask_number("Amount: ")
        add_expense(category, amount)
        print("Added")
    elif start == "2":
        expenses = read_expenses()
        for row in expenses:
            print(f"{row[0]}: {row[1]}")
    elif start == "3":
        expenses = read_expenses()
        print(f"Total: {get_total(expenses)}")
        by_category = get_by_category(expenses)
        for name, amount in by_category.items():
            print(f"{name}: {amount}")
    elif start == "4":
        print("Bye!")
        break
    elif start == "5":
        expenses = read_expenses()
        answer = big(expenses)
        print(f"Biggest expense: {answer[0]}, {answer[1]}")
    elif start == "6":
        expenses = read_expenses()
        category = input("Category: ")
        count = count_expenses(expenses, category)
        print(f"{category}: {count} times")
    else:
        print("Unknown command")
