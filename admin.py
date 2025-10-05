# admin.py
#contains admin functions

from colorama import Fore, Style, init
init(autoreset=True)

from utils import find_customer_by_name

def view_all_accounts(customers):
    print("\n=== All Accounts ===")
    for c in customers:
        print(f"ID: {c['id']} | Name: {c['name']} | Balance: {c['balance']:.2f}")
    print("====================\n")

def view_loan_requests(loan_requests, customers):
    print("\n=== Loan Requests ===")
    for lr in loan_requests:
        cust = next((c for c in customers if c["id"] == lr["customer_id"]), None)
        name = cust["name"] if cust else "Unknown"
        print(f"Customer: {name} | Amount: {lr['amount']} | Status: {lr['status']}")
    print("====================\n")

def approve_loan(loan_requests, customers, customer_id):
    for lr in loan_requests:
        if lr["customer_id"] == customer_id and lr["status"].lower() == "pending":
            lr["status"] = "Approved"
            cust = next((c for c in customers if c["id"] == customer_id), None)
            if cust:
                cust["balance"] += float(lr["amount"])
                cust["loan_requests"].append({"amount": lr["amount"], "status": "Approved"})
            print(Fore.GREEN+ f"Loan approved for customer ID {customer_id}")
            return
    print("No pending loan found.")

def reject_loan(loan_requests, customers, customer_id):
    for lr in loan_requests:
        if lr["customer_id"] == customer_id and lr["status"].lower() == "pending":
            lr["status"] = "Rejected"
            cust = next((c for c in customers if c["id"] == customer_id), None)
            if cust:
                cust["loan_requests"].append({"amount": lr["amount"], "status": "Rejected"})
            print(Fore.BLACK+ f"Loan rejected for customer ID {customer_id}")
            return
    print("No pending loan found.")
