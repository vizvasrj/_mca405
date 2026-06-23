employee_data = [
    ["Ram", "Sales", 85],
    ["Shayam", "IT", 92],
    ["Shiva", "Sales", 88],
    ["Mukesh", "HR", 78],
    ["Suresh", "IT", 95],
    ["Aakash", "HR", 82],
    ["Ramesh", "IT", 88]
]

def analyze_performance(data):
    department_scores = {}
    for employee in data:
        name = employee[0]
        department = employee[1]
        score = employee[2]
        if department not in department_scores:
            department_scores[department] = []
        department_scores[department].append(score)
    
    department_averages = {}
    
    print("--- Department-wise Average Scores ---")
    for department, scores in department_scores.items():
        
        avg_score = sum(scores) / len(scores)
        department_averages[department] = avg_score
        
        print(f"{department}: {avg_score:.2f}")

    best_department = ""
    highest_average = 0
    
    for department, avg_score in department_averages.items():
        if avg_score > highest_average:
            highest_average = avg_score
            best_department = department

    print("\n--- Best Performing Department ---")
    print(f"{best_department} with an average score of {highest_average:.2f}")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    analyze_performance(employee_data)