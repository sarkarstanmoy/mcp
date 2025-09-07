# A simple MCP client to interact with the Hugging Face MCP server.

# Import the necessary libraries.
import asyncio
from fastmcp import Client

# Define the server's entry point.
# This should be the URL for the FastMCP server running in HTTP mode.
SERVER_ENTRYPOINT = "http://localhost:8000/mcp"

async def call_generate_text():
    """
    Connects to the MCP server and calls the 'generate_text' tool.
    """
    # Create an instance of the MCP Client, pointing it to our server.
    client = Client(SERVER_ENTRYPOINT)
    
    # Use an asynchronous context manager to ensure the client is properly closed.
    async with client:
        # Call the 'generate_text' tool with a prompt.
        try:
            print("Calling the 'generate_text' tool...")
            
            # The tool call returns the result directly.
            result = await client.call_tool(
                "generate_text", 
                {"prompt": "function reverseString(str) {"}
            )
            
            # Print the result from the server.
            print("\nGenerated Text:")
            print(result)
            
        except Exception as e:
            print(f"An error occurred: {e}")

# Run the asynchronous client function.
if __name__ == "__main__":
    asyncio.run(call_generate_text())