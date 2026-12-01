def calculate_loan():
    print("Welcome to your Loan Calculator!")
    while True:
        try:
            principal = float(input("\nEnter loan amount: "))
            annual_rate = float(input("Enter annual interest rate (percent): "))
            years = float(input("Enter loan term in years: "))
            
            if principal <= 0 or annual_rate < 0 or years <= 0:
                print("Please enter valid positive numbers.")
                continue
                
            monthly_rate = (annual_rate / 100) / 12
            total_months = int(years * 12)
            
            if annual_rate == 0:
                monthly_payment = principal / total_months
            else:
                monthly_payment = (principal * monthly_rate * (1 + monthly_rate) ** total_months) / ((1 + monthly_rate) ** total_months - 1)
                
            total_payment = monthly_payment * total_months
            total_interest = total_payment - principal
            
            print(f"\n--- Loan Summary ---")
            print(f"Monthly Payment: ${monthly_payment:.2f}")
            print(f"Total Payment: ${total_payment:.2f}")
            print(f"Total Interest: ${total_interest:.2f}")
            
        except ValueError:
            print("Invalid input. Please type numbers only.")
            continue
            
        repeat = input("\nCalculate another loan? (y/n): ").lower()
        if repeat != 'y':
            print("Goodbye!")
            break

calculate_loan()
