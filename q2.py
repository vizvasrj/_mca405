def generate_bill(customer_name, prev_reading, curr_reading, gets_subsidy=False):
    units_consumed = curr_reading - prev_reading
    if units_consumed < 0:
        print("Error: Current reading cannot be less than previous reading.")
        return

    billed_units = units_consumed
    subsidy_discount = 0
    if gets_subsidy:
        if billed_units <= 50:
            billed_units = 0  
        else:
            billed_units = billed_units - 50  

    energy_charge = 0
    if billed_units <= 100:
        energy_charge = billed_units * 5.00
    elif billed_units <= 200:
        energy_charge = (100 * 5.00) + ((billed_units - 100) * 7.00)
    else:
        energy_charge = (100 * 5.00) + (100 * 7.00) + ((billed_units - 200) * 10.00)

    fixed_charge = 40.00
    tax = energy_charge * 0.10  

    total_bill = energy_charge + fixed_charge + tax
    
    print("\n" + "="*45)
    print("electricity bill statement")
    print("="*45)
    print(f"Customer Name   : {customer_name}")
    print(f"Subsidy Status  : {'Eligible (First 50 units free)' if gets_subsidy else 'Not Eligible'}")
    print("-" * 45)
    print(f"Previous Reading: {prev_reading}")
    print(f"Current Reading : {curr_reading}")
    print(f"Units Consumed  : {units_consumed}")
    print(f"Billed Units    : {billed_units}")
    print("-" * 45)
    
    print(f"Energy Charge   : Rs.{energy_charge:.2f}")
    print(f"Fixed Charge    : Rs.{fixed_charge:.2f}")
    print(f"Tax (10%)       : Rs.{tax:.2f}")
    print("-" * 45)
    print(f"TOTAL DUE       : Rs.{total_bill:.2f}")
    print("="*45 + "\n")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    generate_bill(customer_name="Ram", prev_reading=1000, curr_reading=1120, gets_subsidy=False)
    generate_bill(customer_name="Shiva", prev_reading=5000, curr_reading=5350, gets_subsidy=False)
    generate_bill(customer_name="Amit", prev_reading=200, curr_reading=320, gets_subsidy=True)