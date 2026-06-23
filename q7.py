patient_records = [
    {"name": "Aarav", "age": 45, "diagnosis": "Diabetes", "cost": 15000},
    {"name": "Priya", "age": 62, "diagnosis": "Hypertension", "cost": 8500},
    {"name": "Rahul", "age": 12, "diagnosis": "Dengue", "cost": 25000},
    {"name": "Sunita", "age": 55, "diagnosis": "Diabetes", "cost": 16000},
    {"name": "Vikram", "age": 30, "diagnosis": "Fracture", "cost": 45000},
    {"name": "Anjali", "age": 70, "diagnosis": "Hypertension", "cost": 9000},
    {"name": "Rohan", "age": 8, "diagnosis": "Dengue", "cost": 22000}
]

def generate_hospital_summary(records):
    total_patients = len(records)
    total_revenue = 0
    for patient in records:
        total_revenue += patient["cost"]
        
    average_cost = total_revenue / total_patients
    
    diagnosis_counts = {}
    
    for patient in records:
        disease = patient["diagnosis"]
        
        if disease in diagnosis_counts:
            diagnosis_counts[disease] += 1
        else:
            diagnosis_counts[disease] = 1
    
    most_common_disease = ""
    highest_cases = 0
    for disease, count in diagnosis_counts.items():
        if count > highest_cases:
            highest_cases = count
            most_common_disease = disease
    
    minors = 0      
    adults = 0      
    seniors = 0     
    
    for patient in records:
        age = patient["age"]
        if age < 18:
            minors += 1
        elif age <= 60:
            adults += 1
        else:
            seniors += 1
    
    print("\n" + "="*45)
    print("      HOSPITAL SUMMARY REPORT")
    print("="*45)
    print(f"Total Patients Admitted : {total_patients}")
    print("-" * 45)
    print("FINANCIALS:")
    print(f"Total Treatment Revenue : ₹{total_revenue:,.2f}")
    print(f"Average Cost per Patient: ₹{average_cost:,.2f}")
    print("-" * 45)
    print("MEDICAL STATISTICS:")
    print(f"Most Common Diagnosis   : {most_common_disease} ({highest_cases} cases)")
    print("\nAll Diagnoses Count:")
    for disease, count in diagnosis_counts.items():
        print(f"  - {disease}: {count} patient(s)")
    print("-" * 45)
    
    print("DEMOGRAPHICS (Age Groups):")
    print(f"  - Minors (<18)        : {minors}")
    print(f"  - Adults (18-60)      : {adults}")
    print(f"  - Seniors (>60)       : {seniors}")
    print("="*45 + "\n")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    generate_hospital_summary(patient_records)