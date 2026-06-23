class Vehicle:
    def __init__(self, reg_no, owner_name):
        self.reg_no = reg_no
        self.owner_name = owner_name
    
    def calculate_fee(self):
        return 1000  

    def display_details(self):
        print(f"Reg No: {self.reg_no} | Owner: {self.owner_name}")

class TwoWheeler(Vehicle):
    def __init__(self, reg_no, owner_name, engine_cc):
        super().__init__(reg_no, owner_name)
        self.engine_cc = engine_cc
    
    def calculate_fee(self):
        if self.engine_cc > 150:
            return 2500  
        return 1500

class FourWheeler(Vehicle):
    def __init__(self, reg_no, owner_name, car_type):
        super().__init__(reg_no, owner_name)
        self.car_type = car_type
    
    def calculate_fee(self):
        if self.car_type == "SUV":
            return 10000
        return 6000

class CommercialVehicle(Vehicle):
    def __init__(self, reg_no, owner_name, weight_tons):
        super().__init__(reg_no, owner_name)
        self.weight_tons = weight_tons
    
    def calculate_fee(self):
        return 5000 + (self.weight_tons * 1000)

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    print("--- rto vehicle registration system ---\n")
    bike = TwoWheeler("DL 04 AB 1234", "Rahul Sharma", 180)
    car = FourWheeler("MH 12 CD 5678", "Priya Verma", "SUV")
    truck = CommercialVehicle("HR 38 EF 9012", "Amit Singh", 5)
    vehicles = [bike, car, truck]
    print("Registration Details and Fees:\n")
    for vehicle in vehicles:
        vehicle_category = type(vehicle).__name__
        
        vehicle.display_details()
        fee = vehicle.calculate_fee()
        print(f"Category: {vehicle_category}")
        print(f"Registration Fee: Rs. {fee}")
        print("-" * 40)