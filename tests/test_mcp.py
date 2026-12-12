import sys
import pytest
import json

from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

BASE_DIR = Path(__file__).resolve().parent.parent

async def call_mcp_tool(user_id, employee_id):
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(BASE_DIR / "mcp_server.py")],
        env={"USER_ID": user_id},
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool(
                "get_employee_info",
                arguments={"employee_id": employee_id}
            )
            assert not result.isError
            return json.loads(result.content[0].text)
        

@pytest.mark.asyncio
async def test_mcp_authorized_employee():
    results = await call_mcp_tool( "user_001", "EMP00026")
    assert "remuneration" in results    
    assert "expenses" not in results

@pytest.mark.asyncio
async def test_mcp_unauthorized_employee():
    results = await call_mcp_tool("user_001", "EMP00027")
    assert results["employee_id"] == "EMP00027"
    assert "remuneration" not in results
    assert "expenses" not in results
@pytest.mark.asyncio
async def test_mcp_manager_access():
    results = await call_mcp_tool("user_002", "EMP00026")
    assert "remuneration" in results
    assert "expenses" in results

@pytest.mark.asyncio
async def test_mcp_admin_access():
    results = await call_mcp_tool("user_003", "EMP00027")
    assert "remuneration" in results
    assert "expenses" in results