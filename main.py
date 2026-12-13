import sys
import datetime
import json

FILE = "expenses.json"


def load_expenses():
    try:
        with open(FILE, "r") as f:      # which mode reads a file?
            return json.load(f)            # read the list back from the file
    except FileNotFoundError:                           # which error means "file doesn't exist"?
        return []                       # start with an empty list


def save_expenses(expenses):
    with open(FILE, "w") as f:          # which mode writes a file?
        json.dump(expenses, f)             # write the list into the file


try:
    command = sys.argv[1]      # which position holds "add"?
except IndexError:
    sys.exit("Nothing Provided")

if command == "add":
    try:
        amount = float(sys.argv[2])     # convert the text "250" into a number
        category = sys.argv[3]
        today = str(datetime.date.today())   # turn the date into a string
        
        expense = {
            "amount": amount,
            "category": category,
            "date": today,
        }

        expenses=load_expenses()
        expenses.append(expense)
        save_expenses(expenses)

        print(expense)
    except ValueError:
        sys.exit("Invalid value type")
    except IndexError:
        sys.exit("Input not provided correctly")

elif command == "list":                  # 1. which word does the user type?
    expenses = load_expenses()                  # 2. which function gives you the saved list?
    for i, expense in enumerate(expenses, start=1):    # 3. what are you looping over?
        print(f"{i}. {expense['date']} {expense['category']} {expense['amount']}")   # 4. add category and amount

elif command == "total":
    expenses=load_expenses()
    total=0
    for expense in expenses:
        total+=expense['amount']

    print(total)

elif command == "delete":
    try:
        num=int(sys.argv[2])
        if num>=1:
            expenses=load_expenses()
            rem_item=expenses.pop(num-1)
            print(f"{rem_item} was deleted")
            save_expenses(expenses)
        else:
            sys.exit("0 is not accepted")
    except IndexError:
        sys.exit("Expenses number does not exist")
    except ValueError:
        sys.exit("Invalid value")

else:
    sys.exit("Invalid Command")