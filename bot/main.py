import os
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from bson.json_util import dumps
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# Get environment variables
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Validate that environment variables are set
if not all([MONGO_URI, DB_NAME, GEMINI_API_KEY]):
    raise EnvironmentError("Missing required environment variables. Please check your .env file.")

# Configure the Gemini API
try:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-2.5-flash')
except Exception as e:
    raise RuntimeError(f"Failed to configure Gemini API: {e}")


# Initialize FastAPI app
app = FastAPI(
    title="MongoDB and Gemini-Pro Chatbot",
    description="A chatbot that answers questions based on data from a MongoDB database.",
    version="1.0.0"
)

# CORS (Cross-Origin Resource Sharing) middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# MongoDB Client
try:
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
except Exception as e:
    raise RuntimeError(f"Failed to connect to MongoDB: {e}")


@app.get("/", tags=["Root"])
async def read_root():
    """
    Root endpoint to check if the API is running.
    """
    return {"message": "Welcome to the MongoDB and Gemini-Pro Chatbot API!"}


@app.post("/ask", tags=["Chatbot"])
async def ask_question(question: str = Body(..., embed=True, description="The question you want to ask the chatbot.")):
    """
    Ask a question to the chatbot.
    The chatbot will use data from the MongoDB database to formulate an answer.
    """
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    try:
        # This is a simplified example. In a real-world scenario, you'd
        # implement a more sophisticated way to query relevant data.
        # For instance, you might use the question to decide which collections to query
        # and what filters to apply.

        # For this example, we'll fetch some data from all collections.
        db_context = ""
        collection_names = db.list_collection_names()
        for collection_name in collection_names:
            collection = db[collection_name]
            # Fetching a limited number of recent documents as context
            documents = collection.find()
            db_context += f"Collection '{collection_name}':\n"
            db_context += dumps(list(documents), indent=2)
            db_context += "\n\n"

        if not db_context:
            return {"answer": "I couldn't find any data in the database to answer your question."}

        # Constructing the prompt for the Gemini model
        prompt = f"""
        Based on the following data from the MongoDB database, please answer the user's question.
        Your role is to be a helpful assistant that provides answers ONLY based on the provided database context.
        If the information is not in the context, say that you don't have enough information.

        Database Context:
        ---
        {db_context}
        ---

        User Question: {question}

        Answer:
        """

        # Generate content using the Gemini model
        response = model.generate_content(prompt)

        return {"answer": response.text}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")


if __name__ == "__main__":
    # To run this application:
    # 1. Make sure you have an .env file with your credentials.
    # 2. In your terminal, run: uvicorn main:app --reload
    uvicorn.run(app, host="0.0.0.0", port=8000)
