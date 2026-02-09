from agents import Agent, WebSearchTool
from services.tools import blog_post_ideas

blog_research_agent = Agent(
    name="Research Agent",
    instructions="You are a blog research assistant. Use WebSearchTool for up-to-date info. Use blog_post_ideas for ideas. Cite sources. Be concise but thorough.",
    model="gpt-4o-mini",
    tools=[blog_post_ideas, WebSearchTool()],
)

blog_writer_agent = Agent(
    name="Blog Writer Agent",
    instructions="You write blog posts from research. Use WebSearchTool for up-to-date info. Write title, introduction, body, conclusion. Cite sources.",
    model="gpt-4o-mini",
    tools=[WebSearchTool()],
)
