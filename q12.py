class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def calculate_salary(self):
        pass

    def display_salary_slip(self):
        salary = self.calculate_salary()
        print(f"ID: {self.emp_id:<5} | Name: {self.name:<15} | Net Salary: Rs. {salary:.2f}")

class PermanentEmployee(Employee):
    def __init__(self, emp_id, name, basic_pay):
        super().__init__(emp_id, name)
        self.basic_pay = basic_pay

    def calculate_salary(self):
        da = self.basic_pay * 0.20  
        hra = self.basic_pay * 0.10 
        return self.basic_pay + da + hra

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hourly_rate, hours_worked):
        super().__init__(emp_id, name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class ContractEmployee(Employee):
    def __init__(self, emp_id, name, contract_amount):
        super().__init__(emp_id, name)
        self.contract_amount = contract_amount

    def calculate_salary(self):
        return self.contract_amount

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    print("Calculating salaries based on employee category\n")
    emp1 = PermanentEmployee("E001", "Ravi Desai", 40000)
    emp2 = PartTimeEmployee("E002", "Priya Sharma", 500, 60) 
    emp3 = ContractEmployee("E003", "Amit Patel", 35000)
    employee_list = [emp1, emp2, emp3]
    print("monthly salary slips")
    for emp in employee_list:
        emp.display_salary_slip()
