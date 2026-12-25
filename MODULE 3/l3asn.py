def calculate_due():
    bill = float(input("Enter the total bill amount: ₹"))
    paid = float(input("Enter the amount paid: ₹"))

    due = bill - paid

    print("Customer Due Amount: ₹", due)

calculate_due()