# utils.py
#It has helper and authentication functions

def find_customer_by_name(customers, name):
    name_lower = name.strip().lower()
    for c in customers:
        if c["name"].strip().lower() == name_lower:
            return c
    return None

def authenticate(customers, name, pin):
    c = find_customer_by_name(customers, name)
    if c and str(c.get("pin")) == str(pin):
        return c
    return None
