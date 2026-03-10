from analytics.redshift_manager import run_query

def get_performance_by_trend(grain='month'):
    """Fetches time-series data using your EXACT table names."""
    valid_grains = ['year', 'month', 'week', 'date']
    if grain not in valid_grains:
        grain = 'month'
        
    # Updated table name to campaign_performance based on your SQL script
    query = f"""
    SELECT 
        {grain} as time_period,
        SUM(spend) as total_spend,
        SUM(revenue) as total_revenue,
        SUM(conversions) as total_conversions,
        CASE WHEN SUM(spend) > 0 
             THEN (SUM(revenue) - SUM(spend)) / SUM(spend) 
             ELSE 0 END as roi
    FROM sanjay.campaign_performance
    GROUP BY 1
    ORDER BY 1 ASC
    """
    return run_query(query)

def get_top_performing_channels():
    """Joins Fact and Dimension tables using your EXACT table names."""
    query = """
    SELECT 
        c.channel_name,
        SUM(p.spend) as spend,
        SUM(p.revenue) as revenue,
        CASE WHEN SUM(p.spend) > 0 THEN SUM(p.revenue) / SUM(p.spend) ELSE 0 END as roas
    FROM sanjay.campaign_performance p
    JOIN sanjay.channels c ON p.channel_id = c.channel_id
    GROUP BY 1
    ORDER BY revenue DESC
    """
    return run_query(query)