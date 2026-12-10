from Security import get_employee_records
from pprint import pprint

print("\nTEST 1: Employee accessing own record")
pprint(get_employee_records("user_001", "EMP00026"))

print("\nTEST 2: Employee accessing another record")
pprint(get_employee_records("user_001", "EMP00027"))

print("\nTEST 3: Manager accessing own department")
pprint(get_employee_records("user_002", "EMP00027"))

print("\nTEST 4: Manager accessing another department")
pprint(get_employee_records("user_002", "EMP00001"))

print("\nTEST 5: HR administrator")
pprint(get_employee_records("user_003", "EMP00027"))

print("\nTEST 6: Unknown user")
pprint(get_employee_records("fake_user", "EMP00026"))