from analytics.redshift_manager import run_query

try:
    # Use a simple string, no extra formatting
    df = run_query("SELECT count(*) FROM sanjay.campaign_performance")
    print("✅ Connection Successful!")
    print(df)
except Exception as e:
    print(f"❌ Connection Failed: {e}")