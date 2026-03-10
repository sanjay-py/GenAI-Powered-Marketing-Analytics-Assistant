import ollama
import json
from llm.prompts import SYSTEM_PROMPT
from analytics.logger_config import get_logger

logger = get_logger(__name__)

def parse_user_intent(user_query):
    logger.info(f"Received query: {user_query}")
    try:
        response = ollama.chat(
            model='llama3.2:3b',
            messages=[
                {'role': 'system', 'content': SYSTEM_PROMPT},
                {'role': 'user', 'content': user_query}
            ],
            format='json'
        )
        
        raw_content = response['message']['content']
        logger.info(f"LLM Raw Output: {raw_content}")
        
        intent_json = json.loads(raw_content)
        
        # Safety Check: Ensure 'intent' key exists
        if 'intent' not in intent_json:
            logger.error("LLM JSON missing 'intent' key")
            return {"intent": "unknown", "grain": "month"}
            
        return intent_json

    except Exception as e:
        logger.error(f"Failed to parse intent: {str(e)}")
        raise e

def generate_business_insight(data_frame, user_query):
    # Convert dataframe to string for the LLM
    data_summary = data_frame.to_string(index=False)
    
    prompt = f"""
    User Question: {user_query}
    Data: 
    {data_summary}
    
    Act as a Senior Marketing Manager. Summarize the data in 3-4 short bullet points.
    
    STRICT RULES:
    1. Start each line with a bullet point (*).
    2. Use the format: * **Metric**: Value | Insight
    3. Use a single NEW LINE between every bullet point.
    4. Do NOT use italics (_) or extra symbols.
    5. Do NOT include any introductory text or "Executive Summary" headings.
    """
    
    response = ollama.chat(
        model='llama3.2:3b',
        messages=[{'role': 'user', 'content': prompt}]
    )
    return response['message']['content']