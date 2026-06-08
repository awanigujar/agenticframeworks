import os

from crewai import Agent
from crewai.llm import LLM
from dotenv import load_dotenv

load_dotenv()

from crewai import LLM

llm = LLM(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    max_tokens=800
)

# Define your agent with OpenAI LLMexport OPENAI_API_KEY="sk-your-real-key"
hate_speech_detector = Agent(
    role="Hate Speech Detector",
    goal="Analyse the text and identify if any hate speech / offensive language is present",
    llm=llm,
    backstory=(
        "You are a Hate Speech Detector for Twitter who understands details very well and expert negotiator. \
         You can identify hate speech / offensive language in given tweet."
    ),
)
