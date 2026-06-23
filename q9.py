class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.courses = {}  
        self.total_fees = 0 
    
    def enroll(self, course_name, fee):
        if course_name not in self.courses:
            self.courses[course_name] = 0  
            self.total_fees += fee
            print(f"{self.name} enrolled in '{course_name}'. (Fee: ₹{fee})")
        else:
            print(f"{self.name} is already enrolled in '{course_name}'.")

    def add_marks(self, course_name, marks):
        if course_name in self.courses:
            self.courses[course_name] = marks
            print(f"Marks updated for {self.name} in '{course_name}'.")
        else:
            print(f"{self.name} is not enrolled in '{course_name}'.")
    
    def generate_result(self):
        print("\n" + "="*45)
        print(f"MARK SHEET - {self.name} (Roll No: {self.roll_no})")
        print("="*45)
        
        if not self.courses:
            print("No courses enrolled.")
            return

        total_marks = 0
        for course, marks in self.courses.items():
            print(f"Subject: {course:<20} | Marks: {marks}/100")
            total_marks += marks

        num_courses = len(self.courses)
        percentage = total_marks / num_courses

        print("-" * 45)
        print(f"Total Marks : {total_marks} / {num_courses * 100}")
        print(f"Percentage  : {percentage:.2f}%")
        print(f"Total Fees  : ₹{self.total_fees}")
        
        if percentage >= 40:
            print("Result: PASS")
        else:
            print("Result: FAIL")
        print("="*45)

class ManagementSystem:
    def __init__(self):
        self.students = {} 

    
    def register_student(self, roll_no, name):
        if roll_no not in self.students:
            self.students[roll_no] = Student(roll_no, name)
            print(f"Student '{name}' registered successfully!")
        else:
            print("Roll number already exists!")

    
    def get_student(self, roll_no):
        if roll_no in self.students:
            return self.students[roll_no]
        else:
            print("Student not found!")
            return None

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    print("--- MCA STUDENT MANAGEMENT SYSTEM ---")
    college_system = ManagementSystem()
    
    print("\n[1] Registering Students:")
    college_system.register_student("MCA001", "Rahul Sharma")
    college_system.register_student("MCA002", "Pooja Verma")

    
    print("\n[2] Enrolling in Courses:")
    rahul = college_system.get_student("MCA001")
    if rahul:
        rahul.enroll("Advanced Java", 5000)
        rahul.enroll("Database Systems", 4500)

    pooja = college_system.get_student("MCA002")
    if pooja:
        pooja.enroll("Advanced Java", 5000)
    
    print("\n[3] Assigning Marks:")
    if rahul:
        rahul.add_marks("Advanced Java", 82)
        rahul.add_marks("Database Systems", 78)
    if pooja:
        pooja.add_marks("Advanced Java", 35) 
    
    print("\n[4] Generating Results:")
    if rahul:
        rahul.generate_result()
    
    if pooja:
        pooja.generate_result()