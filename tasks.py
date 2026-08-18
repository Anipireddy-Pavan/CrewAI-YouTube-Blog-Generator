from crewai import Task
from agents import blog_researcher, blog_writer


research_task = Task(
    description=(
        "Research the topic {topic}. "
        "Use relevant YouTube video content to understand the topic "
        "and extract important concepts, explanations, and examples."
    ),

    expected_output=(
        "A comprehensive research report about {topic}, "
        "covering the important concepts, explanations, examples, "
        "and key insights."
    ),

    agent=blog_researcher
)


write_task = Task(
    description=(
        "Using the research collected by the researcher, "
        "write a high-quality technical blog about {topic}. "
        "Explain the topic clearly with practical examples."
    ),

    expected_output=(
        "A well-structured technical blog about {topic} with "
        "an introduction, detailed explanation, practical examples, "
        "and conclusion."
    ),

    agent=blog_writer,

    async_execution=False,

    output_file="new-blog-post.md"
)