# A simple MCP server using FastMCP and Hugging Face Transformers.
# This server is designed to be lightweight and suitable for a Raspberry Pi.

# Import necessary libraries.
from fastmcp import FastMCP
from transformers import pipeline
import uvicorn
import os

# Create an instance of the FastMCP server.
mcp = FastMCP(
    name="Hugging Face Text Generation Server",
    instructions="A server that uses a Hugging Face model to generate text based on a prompt."
)

# --- Model Loading and Caching ---
# We'll load the model once when the server starts.
print("Loading Hugging Face model...")
# A smaller model like 'distilgpt2' is chosen for better performance.
generator = pipeline('text-generation', model='Salesforce/codegen-350M-mono')
print("Model loaded successfully!")

# --- MCP Tool Definition ---
@mcp.tool()
def generate_text(prompt: str) -> str:
    """
    This tool takes a prompt and returns generated text from the model.
    It wraps the Hugging Face text generation pipeline.
    """
    try:
        # Generate text using the loaded model.
        generated_response = generator(
            prompt,
            max_new_tokens=50,
            num_return_sequences=1
        )

        # Extract the generated text.
        text = generated_response[0]['generated_text']

        # Format the response as a Node.js code block
        formatted_text = f"```js\n{text.strip()}\n```"
        return formatted_text
        
    except Exception as e:
        # Handle any potential errors during the generation process.
        return f"Error: {str(e)}"

# --- Main entry point for running the server ---
# We use the mcp.run() method to start the server.
if __name__ == "__main__":
    # The server will run using the default stdio transport,
    # which is ideal for a local setup like this.
    mcp.run()