# Hugging Face MCP Project
This project demonstrates a simple client-server application using the FastMCP framework to interact with a Hugging Face language model (distilgpt2) running locally on a Raspberry Pi. The setup is designed to keep all data local, ensuring no information is exposed to the outside world.

Project Files
server.py: The core of the application. It hosts a distilgpt2 model using the transformers library and exposes a single tool, generate_text, which handles text generation requests.

client.py: The client-side script that connects to the server.py and sends a prompt to the generate_text tool.

Requirements
To run this project, you will need to have the following installed on your system:

Python 3.10+

fastmcp

transformers

torch (for the language model)

You can install the necessary Python packages using pip:

pip install fastmcp transformers torch

How to Run
To run this application, you need to start the server in one terminal and the client in another.

Step 1: Start the Server
Open a terminal and navigate to the project directory. Run the server using the fastmcp run command with the HTTP transport flag. This makes the server accessible for the client to connect to.

fastmcp run server.py:mcp --transport http --port 8000

Step 2: Run the Client
Open a new, separate terminal, and run the client.py script. It will connect to the running server, send its prompt, and print the generated text to the console.

python client.py

Expected Output
When the client runs successfully, you should see output similar to this:

Calling the 'generate_text' tool...

Generated Text:
The quick brown fox jumps over the lazy dog. The lazy dog then gets up and says, "Hey, what gives?" The quick brown fox replies, "I was just doing a demonstration!"

The generated text will vary based on the model's output.