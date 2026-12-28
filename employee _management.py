
# 1. Function using *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if 'cap' in options:
        result = min(result, options['cap'])

    return result


print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))


# 2. Custom Exception
class InvalidSalaryError(Exception):
    pass


# 3. Employee Class
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


# 4. Manager Class (Inheritance)
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Name: {self.name}, Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


# 5. Employee Data
employees = [
    {"name": "Arun", "salary": 45000, "city": "Chennai"},
    {"name": "Priya", "salary": 48000, "city": "Chennai"},
    {"name": "Rahul", "salary": 60000, "city": "Mumbai"},
    {"name": "Divya", "salary": 70000, "city": "Chennai"},
    {"name": "Karthik", "salary": 55000, "city": "Bangalore"},
    {"name": "Meena", "salary": 65000, "city": "Delhi"},
    {"name": "Suresh", "salary": 90000, "city": "Chennai"},
    {"name": "Ravi", "salary": 0, "city": "Mumbai"}
]


# 6. List Comprehension - Salary above 50000
above_50000 = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", above_50000)


# 7. Map and Lambda - Add 10% Raise
raised_salaries = list(
    map(lambda emp: {
        **emp,
        "salary": emp["salary"] * 1.10
    }, employees)
)

print("After 10% Raise:")
for emp in raised_salaries:
    print(emp["name"], emp["salary"])


# 8. Filter - Keep Chennai Employees
chennai_employees = list(
    filter(
        lambda emp: emp["city"] == "Chennai",
        employees
    )
)

print(
    "Chennai:",
    [emp["name"] for emp in chennai_employees]
)


# 9. For Loop with Continue and Break
print("\nLoop Output:")

for emp in employees:
    salary = emp["salary"]

    if salary == 0:
        continue

    if salary > 85000:
        break

    print(emp["name"], salary)


# 10. Exception Handling (try, except, finally)
try:
    emp1 = Employee("Rahul", 50000)
    print("\nAnnual Salary:", emp1.annual_salary())

    emp2 = Employee("Invalid Employee", -500)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


# 11. Manager Object
manager = Manager("Suresh", 90000, 10)
print("\nManager Details:")
print(manager.get_details())

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if 'cap' in options:
        result = min(result, options['cap'])

    return result

print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))

class InvalidSalaryError(Exception):
    pass
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"

    class Manager(Employee):
     def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Name: {self.name}, Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )
    employees = [
    {"name": "Arun", "salary": 45000, "city": "Chennai"},
    {"name": "Priya", "salary": 48000, "city": "Chennai"},
    {"name": "Rahul", "salary": 60000, "city": "Mumbai"},
    {"name": "Divya", "salary": 70000, "city": "Chennai"},
    {"name": "Karthik", "salary": 55000, "city": "Bangalore"},
    {"name": "Meena", "salary": 65000, "city": "Delhi"},
    {"name": "Suresh", "salary": 90000, "city": "Chennai"},
    {"name": "Ravi", "salary": 0, "city": "Mumbai"}
]
    above_50000 = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", above_50000)

raised_salaries = list(
    map(
        lambda emp: {
            **emp,
            "salary": emp["salary"] * 1.10
        },
        employees
    )
)

for emp in raised_salaries:
    print(emp["name"], emp["salary"])

chennai_employees = list(
    filter(
        lambda emp: emp["city"] == "Chennai",
        employees
    )
)

print(
    "Chennai:",
    [emp["name"] for emp in chennai_employees]
)    

for emp in employees:
    salary = emp["salary"]

    if salary == 0:
        continue

    if salary > 85000:
        break

    print(emp["name"], salary)

try:
    emp1 = Employee("Rahul", 50000)

    print("Annual Salary:", emp1.annual_salary())

    emp2 = Employee("Invalid Employee", -500)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")

    manager = Manager("Suresh", 90000, 10)

print("Manager Details:")
print(manager.get_details())

