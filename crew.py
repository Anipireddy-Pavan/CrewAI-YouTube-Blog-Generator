from crewai import Crew, Process

from agents import blog_researcher, blog_writer
from tasks import research_task, write_task


crew = Crew(
    agents=[
        blog_researcher,
        blog_writer
    ],

    tasks=[
        research_task,
        write_task
    ],

    process=Process.sequential,

    verbose=True
)


result = crew.kickoff(
    inputs={
        "topic": "AI vs ML vs DL vs Data Science"
    }
)

print(result)