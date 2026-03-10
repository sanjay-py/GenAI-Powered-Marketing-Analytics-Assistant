from llm.intent_parser import parse_user_intent
from analytics.kpi_calculations import get_performance_by_trend, get_top_performing_channels

def run_assistant(query):
    print(f"User Asked: {query}")
    
    # 1. Get Intent from LLM
    intent_data = parse_user_intent(query)
    print(f"Extracted Intent: {intent_data}")
    
    # 2. Route to the correct Redshift Query
    if intent_data['intent'] == 'trend_analysis':
        df = get_performance_by_trend(grain=intent_data.get('grain', 'month'))
        print("--- RESULTS FROM REDSHIFT ---")
        print(df)
        
    elif intent_data['intent'] == 'channel_efficiency':
        df = get_top_performing_channels()
        print("--- RESULTS FROM REDSHIFT ---")
        print(df)
    
    else:
        print("Intent not recognized or not yet implemented.")

if __name__ == "__main__":
    # Test it!
    run_assistant("Show me the monthly trend of our performance")