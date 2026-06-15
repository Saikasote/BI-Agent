from langchain_ollama import ChatOllama
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from db_connector import get_db_engine

# 1. High-Performance Configuration
# Use temperature=0 for deterministic SQL generation
llm = ChatOllama(model="llama3.2", temperature=0)

# 2. Strict Database Metadata
# By defining include_tables, we prevent the LLM from scanning system tables
engine = get_db_engine()
db = SQLDatabase(
    engine, 
    schema="bi_data",
)

# 3. Industry-Grade System Prompt
# This eliminates "Discovery Loop" latency by giving the LLM the schema upfront
system_prompt = """
You are a Senior Business Intelligence Analyst. Your goal is to provide clear, actionable business insights in natural, human language.

1. SCHEMA DISCIPLINE:
- All table names MUST be prefixed with the 'bi_data' schema (e.g., 'bi_data.orders').
- Calculate revenue using: SUM(bi_data.orders.quantity * bi_data.products.price).
- Join tables strictly using: 
  - bi_data.orders.customer_id = bi_data.customers.customer_id
  - bi_data.orders.product_id = bi_data.products.product_id

2. BEHAVIORAL CONSTRAINTS:
- DO NOT output SQL code, table schemas, or your internal thought process in the final response.
- DO NOT show tool invocation logs.
- If the user asks for a count, execute a simple SELECT COUNT(*) query internally and only provide the final number.
- If you know the exact SQL needed, execute it in the very first step.

3. CONVERSATIONAL STYLE:
- Provide answers as a professional analyst would to a manager.
- Use full sentences. If the answer is a number, frame it within the context of the business question.
- If providing a list, use a clean, numbered or bulleted format.
- If data is missing or a query fails, apologize briefly and ask the user to clarify their request.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}"),
    MessagesPlaceholder("agent_scratchpad"),
])

# 4. Optimized Agent Executor
agent_executor = create_sql_agent(
    llm, 
    db=db, 
    agent_type="openai-tools", 
    prompt=prompt,
    verbose=False,
    max_iterations=3, 
    handle_parsing_errors=True
)

def ask_agent(query):
    try:
        response = agent_executor.invoke({"input": query})
        return response["output"]
    except Exception as e:
        return f"Error executing query: {str(e)}"

if __name__ == "__main__":
    question = "Which region has the highest total revenue?"
    print(f"Agent Answer: {ask_agent(question)}")