# main.py
#This is the program entry point

from data import customers, loan_requests
from admin import view_all_accounts, view_loan_requests, approve_loan, reject_loan
from customer import (
    check_balance, deposit, withdraw,
    transfer_money, apply_loan, view_loan_status
)
from colorama import Fore, Style, init

# initialize colorama so colors reset automatically after each print
init(autoreset=True)


def admin_menu():
    while True:
        print("\n===== Admin Menu =====")
        print("1. View All Accounts")
        print("2. View Loan Requests")
        print("3. Approve Loan")
        print("4. Reject Loan")
        print("5. Back to Main Menu")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            view_all_accounts(customers)
        elif choice == "2":
            view_loan_requests(loan_requests, customers)
        elif choice == "3":
            cid = int(input("Enter customer ID: "))
            approve_loan(loan_requests, customers, cid)
        elif choice == "4":
            cid = int(input("Enter customer ID: "))
            reject_loan(loan_requests, customers, cid)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

def customer_menu():
    while True:
        print("\n===== Customer Menu =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. Apply Loan")
        print("6. View Loan Status")
        print("7. Back to Main Menu")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            n, p = input("Name: "), input("PIN: ")
            check_balance(customers, n, p)
        elif choice == "2":
            n, p = input("Name: "), input("PIN: ")
            a = float(input("Amount: "))
            deposit(customers, n, p, a)
        elif choice == "3":
            n, p = input("Name: "), input("PIN: ")
            a = float(input("Amount: "))
            withdraw(customers, n, p, a)
        elif choice == "4":
            n, p = input("Your Name: "), input("Your PIN: ")
            r = input("Receiver Name: ")
            a = float(input("Amount: "))
            transfer_money(customers, n, p, r, a)
        elif choice == "5":
            n = input("Name: ")
            a = float(input("Loan Amount: "))
            apply_loan(loan_requests, customers, n, a)
        elif choice == "6":
            n = input("Name: ")
            view_loan_status(loan_requests, customers, n)
        elif choice == "7":
            break
        else:
            print("Invalid choice.")

def main():
 print(Fore.CYAN + "======================================")
print(Fore.YELLOW + Style.BRIGHT + "        BANK MANAGEMENT SYSTEM")
print(Fore.GREEN + "          Created by Harshini💫")
print(Fore.CYAN + "======================================")
while True:
        print(Fore.MAGENTA + "\n1. Admin")
        print(Fore.MAGENTA + "2. Customer")
        print(Fore.RED + "3. Exit")

        ch = input("Enter choice: ").strip()
        if ch == "1":
            admin_menu()
        elif ch == "2":
            customer_menu()
        elif ch == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
