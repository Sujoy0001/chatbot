MongoDB and Gemini Pro Chatbot with FastAPI
This project is a chatbot application built with FastAPI that answers user questions based on data stored in a MongoDB database. It uses the Google Gemini Pro API to understand natural language queries and generate responses.

Features
FastAPI Backend: A modern, fast (high-performance), web framework for building APIs with Python.

MongoDB Integration: Connects to a MongoDB database to fetch data that provides context for the chatbot's answers.

Gemini Pro API: Leverages Google's powerful generative AI model to understand questions and formulate human-like responses based on the provided data.

Environment-based Configuration: Securely manage your credentials and settings using an .env file.

CORS Enabled: Allows for easy integration with frontend applications running on different domains.

Prerequisites
Python 3.7+

A MongoDB Atlas account or a local MongoDB instance.

A Google AI Studio API key for Gemini Pro.

Setup Instructions
1. Clone the Repository
git clone <repository_url>
cd <repository_directory>

2. Create a Virtual Environment
It's recommended to use a virtual environment to manage project dependencies.

python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

3. Install Dependencies
Install the required Python packages using the requirements.txt file.

pip install -r requirements.txt

4. Configure Environment Variables
Create a file named .env in the root directory of the project. Copy the contents of .env.example (if provided) or add the following variables:

MONGO_URI=your_mongodb_connection_string_here
DB_NAME=your_database_name_here
GEMINI_API_KEY=your_gemini_api_key_here

MONGO_URI: Your MongoDB connection string. For MongoDB Atlas, you can find this in your cluster's "Connect" section.

DB_NAME: The name of the database you want the chatbot to use.

GEMINI_API_KEY: Your API key from Google AI Studio.

5. Running the Application
Once you have completed the setup, you can run the FastAPI application using Uvicorn.

uvicorn main:app --reload

The --reload flag automatically restarts the server when you make changes to the code, which is useful for development.

The API will be available at http://127.0.0.1:8000.

API Endpoints
GET /: A root endpoint to check if the API is running.

POST /ask: The main endpoint for asking questions.

How to use the /ask endpoint:
You can use tools like curl, Postman, or the automatically generated Swagger UI to interact with this endpoint.

Swagger UI (Recommended):
Navigate to http://127.0.0.1:8000/docs in your browser to access the interactive API documentation. You can test the /ask endpoint directly from this interface.

curl Example:

curl -X POST "[http://127.0.0.1:8000/ask](http://127.0.0.1:8000/ask)" \
-H "Content-Type: application/json" \
-d '{"question": "What can you tell me about the products?"}'

How it Works
A user sends a question to the /ask endpoint.

The FastAPI application receives the request.

It connects to the specified MongoDB database and fetches data from the collections. In this example, it fetches the first few documents from each collection to use as context.

The fetched data and the user's question are combined into a prompt.

This prompt is sent to the Google Gemini Pro API.

The Gemini model generates an answer based on the provided context and the question.

The FastAPI application sends the model's response back to the user.

Customization
The current implementation fetches a small sample of data from all collections. For a more advanced chatbot, you could:

Implement more sophisticated logic to determine which collections and documents are relevant to the user's question.

Use techniques like vector embeddings on your MongoDB data for more efficient similarity searches.

Add conversation history to make the chatbot stateful.