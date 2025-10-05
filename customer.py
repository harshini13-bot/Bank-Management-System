# customer.py
#contains customer functions

from colorama import Fore, Style, init
init(autoreset=True)

from utils import authenticate, find_customer_by_name

def check_balance(customers, name, pin):
    cust = authenticate(customers, name, pin)
    if cust:
        print(f"{cust['name']}'s balance: {cust['balance']:.2f}")
    else:
        print("Authentication failed.")

def deposit(customers, name, pin, amount):
    if amount <= 0:
        print("Enter positive amount.")
        return
    cust = authenticate(customers, name, pin)
    if cust:
        cust["balance"] += amount
        print(Fore.GREEN + f"Deposited {amount}. New balance: {cust['balance']}")
    else:
        print("Authentication failed.")

def withdraw(customers, name, pin, amount):
    if amount <= 0:
        print("Enter positive amount.")
        return
    cust = authenticate(customers, name, pin)
    if cust:
        if cust["balance"] >= amount:
            cust["balance"] -= amount
            print(Fore.BLUE+ f"Withdrew {amount}. New balance: {cust['balance']}")
        else:
            print("Insufficient funds.")
    else:
        print("Authentication failed.")

def transfer_money(customers, name, pin, receiver_name, amount):
    sender = authenticate(customers, name, pin)
    receiver = find_customer_by_name(customers, receiver_name)
    if not sender or not receiver:
        print("Sender or receiver not found.")
        return
    if amount <= 0 or sender["balance"] < amount:
        print(Fore.RED+"Invalid amount or insufficient funds.")
        return
    sender["balance"] -= amount
    receiver["balance"] += amount
    print(Fore.GREEN+ f"Transferred {amount} from {sender['name']} to {receiver['name']}.")

def apply_loan(loan_requests, customers, name, amount):
    cust = find_customer_by_name(customers, name)
    if not cust:
        print("Customer not found.")
        return
    loan = {"customer_id": cust["id"], "amount": amount, "status": "Pending"}
    loan_requests.append(loan)
    cust["loan_requests"].append(loan)
    print(f"Loan request submitted for {cust['name']}.")

def view_loan_status(loan_requests, customers, name):
    cust = find_customer_by_name(customers, name)
    if not cust:
        print("Customer not found.")
        return
    print(f"Loan status for {cust['name']}:")
    for lr in loan_requests:
        if lr["customer_id"] == cust["id"]:
            print(f" - {lr['amount']} | {lr['status']}")
