from Security import get_employee_records

def test_employee_can_access_own_remuneration():
    results = get_employee_records(user_id="user_001", employee_id="EMP00026")
    assert "remuneration" in results

def test_employee_cannot_access_others_remuneration():
    results = get_employee_records(user_id="user_001", employee_id="EMP00027")
    assert "remuneration" not in results

def test_employee_cannot_access_expenses():
    results = get_employee_records(user_id="user_001", employee_id="EMP00026")
    assert "expenses" not in results

def test_manager_can_access_department_data():
    results = get_employee_records(user_id="user_002", employee_id="EMP00026")
    assert "remuneration" in results
    assert "expenses" in results

def test_admin_can_access_sensitive_fields():
    results = get_employee_records(user_id="user_003", employee_id="EMP00026")
    assert "remuneration" in results
    assert "expenses" in results

def test_unknown_user_is_rejected():
    results = get_employee_records(user_id="user_999", employee_id="EMP00026")
    assert "error" in results
    assert "remuneration" not in results
    assert "expenses" not in results