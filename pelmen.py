class Employee:
    def __init__(self, name, id):
        self._name = name
        self._id = id
    
    def get_salary(self):
        return 0
    
    def get_info(self):
        return f"Имя: {self._name}, ID: {self._id}"

class HourlyEmployee(Employee):
    def __init__(self, name, id, hourly_rate):
        super().__init__(name, id)
        self.hourly_rate = hourly_rate
        self.__hours_worked = 0
    
    def add_hours(self, hours):
        self.__hours_worked += hours
    
    def get_salary(self):
        salary = self.hourly_rate * self.__hours_worked
        self.__hours_worked = 0  
        return salary

class SalariedEmployee(Employee):
    def __init__(self, name, id, monthly_salary):
        super().__init__(name, id)
        self.monthly_salary = monthly_salary
    
    def get_salary(self):
        return self.monthly_salary

def print_payroll(employees):
    for employee in employees:
        info = employee.get_info()
        salary = employee.get_salary()
        print(f"{info} | Зарплата: {salary} руб.")

if __name__ == "__main__":
    hourly_emp = HourlyEmployee("Иван Петров", "H001", 500)
    salaried_emp = SalariedEmployee("Мария Сидорова", "S001", 50000)
    
    hourly_emp.add_hours(5)
    hourly_emp.add_hours(12) 
    
    employees_list = [hourly_emp, salaried_emp]
    
    print("Ведомость зарплат:")
    print("=" * 12)
    print_payroll(employees_list)
    
    print("\nПосле расчета:")
    print(f"Следующая зарплата почасового сотрудника: {hourly_emp.get_salary()} руб.")


    # я страдал 2.5 часа можно в следующий раз задание поменьше 
    # и обращение к родительскому классу это через super это лишнее мы это не проходили пришлось гуглить как обратиться к нему
