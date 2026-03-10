"""
Query Classifier Module
Detects query type from dataframe structure and user query to determine proper visualization and KPI display
"""
import pandas as pd
from typing import Dict, Tuple

def detect_query_type(df: pd.DataFrame, user_query: str) -> Tuple[str, Dict]:
    """
    Detect the type of query based on dataframe structure and user query.
    
    Args:
        df: Result dataframe from SQL query
        user_query: Original user question
        
    Returns:
        Tuple of (query_type, metadata)
        
    Query Types:
        - executive_summary: Single row, no grouping
        - campaign_analysis: Grouped by campaign
        - sku_analysis: Grouped by product_sku
        - channel_analysis: Grouped by channel
        - time_series_yearly: Grouped by year
        - time_series_monthly: Grouped by month
        - time_series_weekly: Grouped by week
        - ranking: Has LIMIT, sorted by metric
        - comparison: Multiple entities compared
    """
    
    metadata = {
        'num_rows': len(df),
        'columns': list(df.columns),
        'has_time_dimension': False,
        'dimension_column': None,
        'metric_columns': []
    }
    
    # Identify metric columns
    metric_keywords = ['revenue', 'spend', 'impressions', 'clicks', 'conversions', 'roi', 'ctr', 'cvr', 'aov']
    metadata['metric_columns'] = [col for col in df.columns if any(keyword in col.lower() for keyword in metric_keywords)]
    
    # Executive Summary: Single row with aggregated metrics
    if len(df) == 1 and not any(dim in df.columns for dim in ['campaign_name', 'campaign_id', 'product_sku', 'channel_name', 'channel_id', 'year', 'month', 'week']):
        return 'executive_summary', metadata
    
    # Time-Series Detection
    if 'year' in df.columns and 'month' in df.columns:
        metadata['has_time_dimension'] = True
        metadata['dimension_column'] = 'month'
        return 'time_series_monthly', metadata
    elif 'year' in df.columns and 'month' not in df.columns and 'week' not in df.columns:
        metadata['has_time_dimension'] = True
        metadata['dimension_column'] = 'year'
        return 'time_series_yearly', metadata
    elif 'week' in df.columns:
        metadata['has_time_dimension'] = True
        metadata['dimension_column'] = 'week'
        return 'time_series_weekly', metadata
    
    # Entity-Based Analysis
    if 'campaign_name' in df.columns or 'campaign_id' in df.columns:
        metadata['dimension_column'] = 'campaign_name' if 'campaign_name' in df.columns else 'campaign_id'
        # Check if it's a ranking query (typically has LIMIT and is sorted)
        if len(df) <= 10 and len(df) > 1:
            return 'ranking', metadata
        return 'campaign_analysis', metadata
    
    if 'product_sku' in df.columns:
        metadata['dimension_column'] = 'product_sku'
        if len(df) <= 10 and len(df) > 1:
            return 'ranking', metadata
        return 'sku_analysis', metadata
    
    if 'channel_name' in df.columns or 'channel_id' in df.columns:
        metadata['dimension_column'] = 'channel_name' if 'channel_name' in df.columns else 'channel_id'
        return 'channel_analysis', metadata
    
    # Default: Ranking if multiple rows with metrics
    if len(df) > 1:
        # Find first non-metric column as dimension
        dimension_cols = [col for col in df.columns if col not in metadata['metric_columns']]
        if dimension_cols:
            metadata['dimension_column'] = dimension_cols[0]
        return 'ranking', metadata
    
    # Fallback
    return 'executive_summary', metadata


def get_visualization_config(query_type: str, metadata: Dict) -> Dict:
    """
    Get visualization configuration based on query type.
    
    Returns:
        Dict with keys: chart_type, orientation, show_chart, chart_title
    """
    
    configs = {
        'executive_summary': {
            'chart_type': None,
            'orientation': None,
            'show_chart': False,
            'chart_title': None
        },
        'campaign_analysis': {
            'chart_type': 'bar',
            'orientation': 'v',
            'show_chart': True,
            'chart_title': 'Campaign Performance'
        },
        'sku_analysis': {
            'chart_type': 'bar',
            'orientation': 'h',  # Horizontal for long SKU names
            'show_chart': True,
            'chart_title': 'SKU Performance'
        },
        'channel_analysis': {
            'chart_type': 'bar',
            'orientation': 'v',
            'show_chart': True,
            'chart_title': 'Channel Performance'
        },
        'time_series_yearly': {
            'chart_type': 'line',
            'orientation': None,
            'show_chart': True,
            'chart_title': 'Yearly Trend'
        },
        'time_series_monthly': {
            'chart_type': 'line',
            'orientation': None,
            'show_chart': True,
            'chart_title': 'Monthly Trend'
        },
        'time_series_weekly': {
            'chart_type': 'line',
            'orientation': None,
            'show_chart': True,
            'chart_title': 'Weekly Trend'
        },
        'ranking': {
            'chart_type': 'bar',
            'orientation': 'v',
            'show_chart': True,
            'chart_title': 'Top Performers'
        },
        'comparison': {
            'chart_type': 'bar',
            'orientation': 'v',
            'show_chart': True,
            'chart_title': 'Comparison'
        }
    }
    
    return configs.get(query_type, configs['executive_summary'])


def get_kpi_display_mode(query_type: str) -> str:
    """
    Get KPI display mode based on query type.
    
    Returns:
        'all_kpis' | 'top_performer' | 'trend_indicator' | 'top_three'
    """
    
    modes = {
        'executive_summary': 'all_kpis',
        'campaign_analysis': 'top_performer',
        'sku_analysis': 'top_performer',
        'channel_analysis': 'all_kpis',
        'time_series_yearly': 'trend_indicator',
        'time_series_monthly': 'trend_indicator',
        'time_series_weekly': 'trend_indicator',
        'ranking': 'top_three',
        'comparison': 'top_performer'
    }
    
    return modes.get(query_type, 'all_kpis')
