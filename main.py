import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read provider choice
provider = os.getenv("PROVIDER", "groq").lower()

# Create LLM based on provider choice
if provider == "groq":
    from langchain_groq import ChatGroq
    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL", "llama3-8b-8192"),
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY")
    )

elif provider == "google":
    from langchain_google_genai import ChatGoogleGenerativeAI
    llm = ChatGoogleGenerativeAI(
        model=os.getenv("GOOGLE_MODEL", "gemini-1.5-flash"),
        temperature=0,
        api_key=os.getenv("GOOGLE_API_KEY")
    )

elif provider == "openai":
    from langchain_openai import ChatOpenAI
    llm = ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
        api_key=os.getenv("OPENAI_API_KEY")
    )

else:
    raise ValueError(f"Unknown PROVIDER: {provider}")

# Ask user for a question
user_question = input("Enter your question: ")

# Build messages
messages = [
    ("system", "You are a helpful assistant."),
    ("human", user_question)
]

# Send request to AI model
print("\n[INFO] Sending request...\n")
response = llm.invoke(messages)

# Show output
print("======== AI RESPONSE ========")
print(response.content if hasattr(response, "content") else str(response))
print("=============================")
