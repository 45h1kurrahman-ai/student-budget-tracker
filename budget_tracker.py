# Monthly Student Budget & Savings Tracker

def analyze_budget(allowance, expenses):
    total_expense = sum(expenses.values())
    savings = allowance - total_expense
    
    print(f"Monthly Allowance: {allowance} BDT")
    print(f"Total Expenses: {total_expense} BDT")
    print("-" * 30)
    
    for category, amount in expenses.items():
        print(f"{category}: {amount} BDT")
        
    print("-" * 30)
    if savings > 0:
        print(f"Total Savings: {savings} BDT (Great job!)")
    elif savings == 0:
        print("Total Savings: 0 BDT (Break-even)")
    else:
        print(f"Deficit: {abs(savings)} BDT (Over budget!)")

if __name__ == "__main__":
    monthly_allowance = 5000
    my_expenses = {
        "College Transport": 1200,
        "Books & Stationery": 850,
        "Tiffin & Snacks": 1100,
        "Mobile Data": 450
    }
    
    analyze_budget(monthly_allowance, my_expenses)
