import json
import logging
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

logging.basicConfig(level=logging.INFO, format='%(asctime)s | %(levelname)s | %(message)s')

with open(BASE_DIR / 'data' / 'employee.json') as f:
    employee_data = json.load(f)        

with open(BASE_DIR / 'data' / 'users.json') as f:
    users = json.load(f)


employee_index = {emp["employee_id"]: emp for emp in employee_data}
PUBLIC_FIELDS = ["employee_id", "year", "department", "title"]
VALID_ROLES = ["hr_admin", "manager", "employee"]

def get_employee_records(user_id, employee_id):
    user =users.get(user_id)
    if not user:
        logging.warning(f"unknown user_id: {user_id}")
        return {"error": "Access denied"}

    role = user.get("role")
    if role not in VALID_ROLES:
        logging.warning(f"invalid role for user_id {user_id}: {role}")
        return {"error": "Access denied"}

    employee = employee_index.get(employee_id)
    if not employee:
        logging.warning(f"unknown employee_id: {employee_id}")
        return {"error": "Employee not found"}  

    allowed_fields = PUBLIC_FIELDS.copy()
    if role == "hr_admin":
        allowed_fields += ["remuneration", "expenses"]

    elif role == "manager":
        if employee["department"] == employee["department"]:
            allowed_fields += ["remuneration", "expenses"]

    elif role == "employee":
        if user["employee_id"] == employee_id:
            allowed_fields.append("remuneration")

    results = {field: employee[field] for field in allowed_fields if field in employee}

    logging.info("user=%s requested role=%s, record=%s, allowed_fields=%s", user_id, role, employee_id, allowed_fields)

    return results