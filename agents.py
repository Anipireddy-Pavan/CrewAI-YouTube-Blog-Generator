from crewai import Agent, LLM
from tools import yt_tool


# Local Ollama LLM
llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)


# --------------------------------------------------
# Researcher Agent
# --------------------------------------------------

blog_researcher = Agent(
    role="YouTube Blog Content Researcher",

    goal=(
        "Find and analyze relevant YouTube video content about {topic}. "
        "Extract important concepts, explanations, examples, and key insights "
        "that can be used to create a high-quality technical blog."
    ),

    verbose=True,
    memory=False,

    backstory=(
        "You are an expert technical researcher specializing in "
        "Artificial Intelligence, Data Science, Machine Learning, "
        "Generative AI, and Agentic AI. "
        "You are skilled at understanding technical video content "
        "and extracting useful information."
    ),

    llm=llm,

    tools=[yt_tool],

    allow_delegation=False
)


# --------------------------------------------------
# Blog Writer Agent
# --------------------------------------------------

blog_writer = Agent(
    role="Technical Blog Writer",

    goal=(
        "Write a compelling and easy-to-understand technical blog "
        "about {topic} using the research collected from relevant "
        "YouTube videos."
    ),

    verbose=True,
    memory=False,

    backstory=(
        "You are an experienced technical writer with a flair for "
        "simplifying complex technical concepts. "
        "You create engaging narratives that educate readers while "
        "keeping the content practical and easy to understand."
    ),

    llm=llm,

    tools=[],

    allow_delegation=False
)