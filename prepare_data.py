import json

with open('data/employee.json', 'r') as f:
    employee_data = json.load(f)

for i, employee in enumerate(employee_data):
    employee["employee_id"] = f"EMP{i:05d}"
    employee.pop("name", None)

with open('data/employee.json', 'w') as f:
    json.dump(employee_data, f, indent=4)   

print(f"Processed {len(employee_data)} employee records and updated employee IDs.")
print(employee_data[0])