# budget_buddy.py

# Budget Buddy — a command-line tool to track your allowance, log expenses, and see how much money you have left.

from datetime import date

import gspread

SHEET_ID = "1t2lhCmGjhqRKhAIX66pe7XJEE6icEA1HUH7hya2R1_A"
BANK_ACCOUNT_TAB_GID = 637921414


def connect_to_sheet():
    gc = gspread.oauth()
    spreadsheet = gc.open_by_key(SHEET_ID)
    return spreadsheet.get_worksheet_by_id(BANK_ACCOUNT_TAB_GID)


def main():
    print("Welcome to Budget Buddy!")
    print("Commands: allowance, add, list, total, help, quit")
    sheet = connect_to_sheet()
    total = float(input("What is the total amount of money you have? "))
    expenses = []

    while True:
        command = input("> ").strip().lower()

        if command == "quit":
            print("Goodbye!")
            break
        elif command == "allowance":
            allowance = float(input("What is your monthly allowance? "))
            total += allowance
            print(f"Allowance of ${allowance:.2f} added. New total: ${total:.2f}")
            sheet.append_row([
                date.today().strftime("%m/%d/%y"), "Allowance", "", "",
                f"{allowance:.2f}", f"{total:.2f}",
            ])

        elif command == "add":
            expense_count = "yes"
            while expense_count == "yes":
                expense = float(input("What is the expense amount: "))
                expense_name = input("What is the expense name: ")
                expenses.append((expense_name, expense))
                total -= expense
                sheet.append_row([
                    date.today().strftime("%m/%d/%y"), expense_name, "",
                    f"-{expense:.2f}", "", f"{total:.2f}",
                ])
                expense_count = input("Do you have another expense? (yes/no): ").strip().lower()
        elif command == "list":
            if not expenses:
                print("No expenses recorded yet.")
            else:
                for expense_name, expense in expenses:
                    print(f"Expense: {expense_name}, Amount: ${expense:.2f}")

        elif command == "total":
            print(f"Total money in bank: ${total:.2f}")
        elif command == "help":
            print("Commands: allowance, add, list, total, budget, help, quit")

        else:
            print("Unknown command. Type 'help' to see the options.")



# This runs main() only when you run the file directly.
if __name__ == "__main__":
    main()
