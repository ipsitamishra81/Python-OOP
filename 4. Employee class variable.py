class Employee:
    company_name = "ABC Ltd"
    
    def __init__(self, employee_name):
        self.employee_name = employee_name
        
e = Employee("John")
print(e.employee_name, Employee.company_name)