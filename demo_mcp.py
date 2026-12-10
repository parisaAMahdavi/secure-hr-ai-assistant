import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

Base_DIR = Path(__file__).resolve().parent

async def test_mcp(user_id, employee_id):

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(Base_DIR / "mcp_server.py")],
        env={"USER_ID": user_id},
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print(f"\nAvailable tools:")
            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

            result = await session.call_tool("get_employee_info", arguments={"employee_id": employee_id})
            print(f"\nResult for user_id={user_id}, Requested records={employee_id}:")

            for content in result.content:
                print(content.text)

async def main():
    await test_mcp("user_001", "EMP00026")  # Employee accessing own record
    await test_mcp("user_001", "EMP00027")  # Employee accessing another record
    await test_mcp("user_003", "EMP00027")  # Manager accessing

if __name__ == "__main__":
    asyncio.run(main())