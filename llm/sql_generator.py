import ollama
from llm.prompts import SQL_GENERATOR_PROMPT
from analytics.logger_config import get_logger

logger = get_logger(__name__)

def generate_sql(user_query):
    logger.info(f"Generating SQL for: {user_query}")
    
    response = ollama.chat(
        model='llama3.2:3b',
        messages=[
            {'role': 'system', 'content': SQL_GENERATOR_PROMPT},
            {'role': 'user', 'content': user_query}
        ]
    )
    
    sql = response['message']['content'].strip()
    # Remove markdown backticks if the LLM accidentally includes them
    sql = sql.replace('```sql', '').replace('```', '').strip()
    
    logger.info(f"Generated SQL: {sql}")
    return sql