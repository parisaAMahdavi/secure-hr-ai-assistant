import os
from mcp.server.fastmcp import FastMCP
from Security import get_employee_records

mcp = FastMCP("Secure HR AI Assistant")

USER_ID = os.environ.get("USER_ID", "unknown")

@mcp.tool()
def get_employee_info(employee_id: str) -> dict:
    """
    Get employee information based on the provided employee_id.
    Access is controlled based on current users's access rights.

    arguments:
    - employee_id: str, the ID of the employee whose information is requested.
    """
    return get_employee_records(user_id=USER_ID, employee_id=employee_id)

if __name__ == "__main__":
    mcp.run(transport="stdio")