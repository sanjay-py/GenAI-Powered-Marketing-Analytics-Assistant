"""
Metric Calculator Module
Calculates comprehensive marketing metrics from dataframe results
"""
import pandas as pd
from typing import Dict, List, Optional

def calculate_comprehensive_metrics(df: pd.DataFrame) -> Dict[str, float]:
    """
    Calculate all marketing KPIs from the dataframe.
    
    Args:
        df: DataFrame with columns like revenue, spend, impressions, clicks, conversions
        
    Returns:
        Dictionary with calculated metrics
    """
    metrics = {}
    
    # Direct metrics (sum across all rows)
    if 'revenue' in df.columns:
        metrics['Revenue'] = df['revenue'].sum()
    if 'spend' in df.columns:
        metrics['Spend'] = df['spend'].sum()
    if 'impressions' in df.columns:
        metrics['Impressions'] = df['impressions'].sum()
    if 'clicks' in df.columns:
        metrics['Clicks'] = df['clicks'].sum()
    if 'conversions' in df.columns:
        metrics['Conversions'] = df['conversions'].sum()
    
    # Calculated metrics
    if 'revenue' in df.columns and 'spend' in df.columns:
        total_revenue = df['revenue'].sum()
        total_spend = df['spend'].sum()
        if total_spend > 0:
            metrics['ROI'] = ((total_revenue - total_spend) / total_spend) * 100  # As percentage
            metrics['Profit %'] = ((total_revenue - total_spend) / total_revenue) * 100
        metrics['Profit'] = total_revenue - total_spend
    
    if 'clicks' in df.columns and 'impressions' in df.columns:
        total_clicks = df['clicks'].sum()
        total_impressions = df['impressions'].sum()
        if total_impressions > 0:
            metrics['CTR'] = (total_clicks / total_impressions) * 100  # As percentage
    
    if 'conversions' in df.columns and 'clicks' in df.columns:
        total_conversions = df['conversions'].sum()
        total_clicks = df['clicks'].sum()
        if total_clicks > 0:
            metrics['CVR'] = (total_conversions / total_clicks) * 100  # As percentage
    
    if 'revenue' in df.columns and 'conversions' in df.columns:
        total_revenue = df['revenue'].sum()
        total_conversions = df['conversions'].sum()
        if total_conversions > 0:
            metrics['AOV'] = total_revenue / total_conversions  # Average Order Value
    
    return metrics


def format_metric_value(metric_name: str, value: float) -> str:
    """
    Format metric value based on its type.
    
    Args:
        metric_name: Name of the metric
        value: Numeric value
        
    Returns:
        Formatted string
    """
    # Currency metrics
    if metric_name in ['Revenue', 'Spend', 'Profit', 'AOV']:
        return f"${value:,.2f}"
    
    # Percentage metrics
    elif metric_name in ['ROI', 'CTR', 'CVR', 'Profit %']:
        return f"{value:.2f}%"
    
    # Count metrics
    elif metric_name in ['Impressions', 'Clicks', 'Conversions']:
        return f"{int(value):,}"
    
    # Default
    else:
        return f"{value:,.2f}"


def extract_requested_metrics(user_query: str) -> Optional[List[str]]:
    """
    Extract specific metrics mentioned in the user query.
    
    Args:
        user_query: The user's question
        
    Returns:
        List of metric names if specific metrics mentioned, None for all metrics
    """
    query_lower = user_query.lower()
    
    # Metric aliases mapping
    metric_keywords = {
        'revenue': 'Revenue',
        'sales': 'Revenue',
        'spend': 'Spend',
        'cost': 'Spend',
        'budget': 'Spend',
        'impressions': 'Impressions',
        'views': 'Impressions',
        'clicks': 'Clicks',
        'conversions': 'Conversions',
        'ctr': 'CTR',
        'click-through rate': 'CTR',
        'click through rate': 'CTR',
        'cvr': 'CVR',
        'conversion rate': 'CVR',
        'roi': 'ROI',
        'return on investment': 'ROI',
        'aov': 'AOV',
        'average order value': 'AOV',
        'profit': 'Profit',
    }
    
    requested = set()
    for keyword, metric_name in metric_keywords.items():
        if keyword in query_lower:
            requested.add(metric_name)
    
    # If no specific metrics mentioned, return None (show all)
    if not requested:
        return None
    
    return list(requested)
