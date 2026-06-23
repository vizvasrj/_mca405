students_data = [
    {"name": "Shayam", "marks": {"Math": 85, "Science": 90, "English": 88}},
    {"name": "Ram", "marks": {"Math": 35, "Science": 50, "English": 60}},   
    {"name": "Kanaha", "marks": {"Math": 95, "Science": 92, "English": 96}},
    {"name": "Mukesh", "marks": {"Math": 70, "Science": 65, "English": 75}},
    {"name": "Sonu", "marks": {"Math": 45, "Science": 42, "English": 48}}
]

def process_results(students):
    for student in students:
        marks = list(student["marks"].values())
        total_marks = sum(marks)
        avg_marks = total_marks / len(marks)

        passed_all = True
        for mark in marks:
            if mark < 40:
                passed_all = False
                break
                
        student["passed"] = passed_all
        
        if not passed_all:
            student["cgpa"] = 0.0
            student["grade"] = "F"
        else:
            student["cgpa"] = round(avg_marks / 10, 2)
            
            if avg_marks >= 90:
                student["grade"] = "A"
            elif avg_marks >= 80:
                student["grade"] = "B"
            elif avg_marks >= 70:
                student["grade"] = "C"
            elif avg_marks >= 60:
                student["grade"] = "D"
            else:
                student["grade"] = "E"

def generate_rank_list(students):
    ranked_students = sorted(students, key=lambda x: x["cgpa"], reverse=True)
    
    print("\n--- RANK LIST ---")
    print("Rank, Name, CGPA, Grade, Status")
    
    rank = 1
    for student in ranked_students:
        status = "Pass" if student["passed"] else "Fail"
        print(f"{rank}, {student['name']}, {student['cgpa']}, {student['grade']}, {status}")
        rank += 1

def determine_pass_percentage(students):
    total_students = len(students)
    passed_students = 0
    for student in students:
        if student["passed"]:
            passed_students += 1
            
    pass_percentage = (passed_students / total_students) * 100
    
    print("\n--- PASS PERCENTAGE ---")
    print(f"Total Students : {total_students}")
    print(f"Students Passed: {passed_students}")
    print(f"Pass Percentage: {pass_percentage:.2f}%")
    print("-----------------------\n")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    process_results(students_data)
    generate_rank_list(students_data)
    determine_pass_percentage(students_data)