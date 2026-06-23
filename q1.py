import random
def generate_student_data(num_students=100):
    students = []
    for i in range(1, num_students + 1):
        student = {
            "roll_no": f"CS{1000 + i}",
            "name": f"Student {i}",
            "semester": random.randint(1, 8),
            "sgpa": round(random.uniform(3.5, 10.0), 2) 
        }
        students.append(student)
    return students

def report_top_10_performers(students):
    print("\nReport 1: Top 10 Performers")    
    sorted_students = sorted(students, key=lambda x: x['sgpa'], reverse=True)
    top_10 = sorted_students[:10]
    print(f"{'Rank':<5}|{'Roll No':<10}|{'Name':<10}|{'Semester':<5}|{'SGPA':<5}")
    for rank, s in enumerate(top_10, start=1):
        print(f"{rank:<5}|{s['roll_no']:<10}|{s['name']:<10}|{s['semester']:<5}|{s['sgpa']:<5}")

def report_semester_average(students):
    print("\nReport 2: Semester-wise Average SGPA")  
    semester_data = {}
    for s in students:
        sem = s['semester']
        if sem not in semester_data:
            semester_data[sem] = {'total_sgpa': 0, 'student_count': 0}
        semester_data[sem]['total_sgpa'] += s['sgpa']
        semester_data[sem]['student_count'] += 1
    print(f"{'Semester':<10}|{'Average SGPA':<10}|{'No. of Students':<15}")
    for sem in sorted(semester_data.keys()):
        avg_sgpa = semester_data[sem]['total_sgpa'] / semester_data[sem]['student_count']
        count = semester_data[sem]['student_count']
        print(f"{sem:<10}|{avg_sgpa:<10.2f}|{count:<15}")

def report_academic_probation(students):
    print("\nReport 3: Students on Academic Probation")    
    probation_students = [s for s in students if s['sgpa'] < 5.0]
    if not probation_students:
        print("No students are on academic probation.")
    else:
        print(f"{'Roll No':<10}|{'Name':<10}|{'Semester':<5}|{'SGPA':<5}")
        probation_students.sort(key=lambda x: x['sgpa'])
        for s in probation_students:
            print(f"{s['roll_no']:<10}|{s['name']:<10}|{s['semester']:<5}|{s['sgpa']:<5}")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    student_records = generate_student_data(100)
    report_top_10_performers(student_records)
    report_semester_average(student_records)
    report_academic_probation(student_records)