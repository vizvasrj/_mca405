class Doctor:
    def __init__(self, doc_id, name, specialty, fee):
        self.doc_id = doc_id
        self.name = name
        self.specialty = specialty
        self.fee = fee  

    def display_info(self):
        print(f"Dr. {self.name} | Specialty: {self.specialty} | Fee: Rs. {self.fee}")

class Patient:
    def __init__(self, pat_id, name, age, disease):
        self.pat_id = pat_id
        self.name = name
        self.age = age
        self.disease = disease

    def display_info(self):
        print(f"Patient: {self.name} | Age: {self.age} | Issue: {self.disease}")

class Appointment:
    def __init__(self, appt_id, patient, doctor, date):
        self.appt_id = appt_id
        self.patient = patient
        self.doctor = doctor
        self.date = date

    def schedule(self):
        print("\n--- appointment scheduled ---")
        print(f"ID: {self.appt_id} | Date: {self.date}")
        print(f"Patient {self.patient.name} has an appointment with Dr. {self.doctor.name}.")

class Billing:
    def __init__(self, bill_id, patient, doctor, medicine_charge, room_charge):
        self.bill_id = bill_id
        self.patient = patient
        self.doctor = doctor
        self.medicine_charge = medicine_charge
        self.room_charge = room_charge

    def generate_bill(self):
        total_amount = self.doctor.fee + self.medicine_charge + self.room_charge
        print("\n" + "="*40)
        print("hospital billing invoice")
        print("="*40)
        print(f"Bill No         : {self.bill_id}")
        print(f"Patient Name    : {self.patient.name}")
        print(f"Doctor Consulted: Dr. {self.doctor.name}")
        print("-" * 40)
        print(f"Consultation Fee: Rs. {self.doctor.fee}")
        print(f"Medicine Charge : Rs. {self.medicine_charge}")
        print(f"Room Charge     : Rs. {self.room_charge}")
        print("-" * 40)
        print(f"TOTAL AMOUNT DUE: Rs. {total_amount}")
        print("="*40)

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    print("--- hospital management system ---\n")
    print("Available Doctors:")
    doc1 = Doctor("D01", "Ramesh Gupta", "Cardiologist", 1000)
    doc2 = Doctor("D02", "Sunita Sharma", "General Physician", 500)
    doc1.display_info()
    doc2.display_info()
    
    print("\nRegistered Patients:")
    pat1 = Patient("P01", "Amit Kumar", 45, "Chest Pain")
    pat2 = Patient("P02", "Pooja Verma", 28, "Viral Fever")
    pat1.display_info()
    pat2.display_info()
    
    appt1 = Appointment("A1001", pat1, doc1, "25-Jan-2026")
    appt2 = Appointment("A1002", pat2, doc2, "26-Jan-2026")
    
    appt1.schedule()
    appt2.schedule()

    bill1 = Billing("B5001", pat1, doc1, medicine_charge=1500, room_charge=2000)
    bill1.generate_bill()

    bill2 = Billing("B5002", pat2, doc2, medicine_charge=800, room_charge=0)
    bill2.generate_bill()