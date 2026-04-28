app = None
policy = None
claimed = False

def apply():
    global app
    name = input("Name: ")
    age = int(input("Age: "))
    coverage = int(input("Coverage: "))
    cond = int(input("Conditions: "))

    if not name or not age or not coverage:
        print("KYC pending")
        return

    app = {"age": age, "coverage": coverage, "cond": cond}
    print("Application submitted")


def premium(a):
    base = a["coverage"] * 0.005
    f = 0 if a["age"] < 36 else 0.5 if a["age"] <= 50 else 1 if a["age"] <= 60 else 2
    return base + base*f + a["cond"]*500


def approve():
    global policy
    if not app:
        print("No application")
        return

    policy = {"coverage": app["coverage"], "active": True}
    print("Approved! Premium:", premium(app))


def reject():
    global app
    app = None
    print("Rejected: High risk")


def claim():
    global claimed
    if not policy or not policy["active"]:
        print("Policy lapsed. Please renew first")
        return

    if claimed:
        print("Duplicate claim")
        return

    amt = int(input("Claim amount: "))
    claimed = True

    if amt > policy["coverage"]:
        print("Capped at", policy["coverage"])
    else:
        print("Claim submitted:", amt)



while True:
    print("\n1.Apply 2.Approve 3.Reject 4.Claim 5.Exit")
    ch = input("Choose: ")

    if ch == "1": apply()
    elif ch == "2": approve()
    elif ch == "3": reject()
    elif ch == "4": claim()
    else: break