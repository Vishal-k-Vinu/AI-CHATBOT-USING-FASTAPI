
# Setup Groq and tavily api key

import os
from dotenv import load_dotenv
load_dotenv()
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")

# Setup llm and tools

from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults

groq_llm = ChatGroq (model= "llama-3.3-70b-versatile")
search_tool = TavilySearchResults (max_results = 2)

# Setup AI Agent and search funtionality

from langgraph.prebuilt import create_react_agent
from langchain_core.messages import AIMessage

def get_response_from_agent(llm_id , llm_provider , allowed_search , query , system_prompt):
    if llm_provider.lower() == "groq":  
        llm = ChatGroq (model= llm_id, api_key= GROQ_API_KEY)
    tools = [TavilySearchResults (max_results = 2)]  if allowed_search else []  
    agent = create_react_agent(
    model=llm,
    tools=tools,
    system_message=system_prompt)

    state = {"messages": query}
    response = agent.invoke(state)
    messages = response.get("messages")
    ai_messages = [message.content for message in messages if isinstance(message, AIMessage)]
    return (ai_messages[-1])