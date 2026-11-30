
employees = {
    "emp_id": 101,
    "emp_name": "John",
    "emp_dept": "IT",
    "emp_salary": 5000,
    "emp_exp": 5
}

employees["emp_joinDT"] = 2025#Q1
dept = employees.get("emp_dept")#Q2
print("Emp dept:", dept)
keys = employees.keys()#Q3
print("Keys:", keys)
values = employees.values()#Q4
print("Values:", values)