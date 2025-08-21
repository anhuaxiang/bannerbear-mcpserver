from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp import ClientSession
import asyncio
import json

server = StdioServerParameters(
    command='python',  # Replace with the actual path to your Python interpreter
    args=[
        "/Users/yanrujing/Desktop/workspace/code/bannerbear-mcp/src/bannerbear_mcp/server.py",
    ],
    env={
        "BANNERBEAR_API_KEY": "your bannerbear project api key",  # Replace with your actual Apollo API key
    }
)


async def main():
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            try:
                response = await session.list_tools()
                result = response.model_dump()['tools']
                print(json.dumps(result, indent=4, ensure_ascii=False))
            except Exception as e:
                print(f"Error listing tools: {e}")

            try:
                response = await session.call_tool(
                    'List_all_templates',
                    arguments={

                    }
                )
                result = response.model_dump()['content']
                print(json.dumps(result, indent=4, ensure_ascii=False))
            except Exception as e:
                print(f"Error calling tool : {e}")


if __name__ == "__main__":
    asyncio.run(main())
