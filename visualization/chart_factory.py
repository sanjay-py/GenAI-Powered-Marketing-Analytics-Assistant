"""
Chart Factory Module
Creates appropriate visualizations based on query type and data structure
"""
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from typing import Optional

def create_chart(df: pd.DataFrame, query_type: str, metadata: dict) -> Optional[go.Figure]:
    """
    Create appropriate chart based on query type.
    
    Args:
        df: Dataframe to visualize
        query_type: Type of query detected
        metadata: Additional metadata from query classifier
        
    Returns:
        Plotly figure or None if no chart should be shown
    """
    
    if query_type == 'executive_summary':
        # No chart for executive summaries
        return None
    
    # Get dimension and metric columns
    dimension_col = metadata.get('dimension_column', df.columns[0])
    metric_cols = metadata.get('metric_columns', [])
    
    # Default to second column if no metrics identified
    metric_col = metric_cols[0] if metric_cols else df.columns[1]
    
    # Time-Series: Line Chart
    if query_type in ['time_series_yearly', 'time_series_monthly', 'time_series_weekly']:
        return create_line_chart(df, dimension_col, metric_col, query_type)
    
    # SKU Analysis: Horizontal Bar Chart
    elif query_type == 'sku_analysis':
        return create_horizontal_bar_chart(df, dimension_col, metric_col)
    
    # Campaign/Channel/Ranking: Vertical Bar Chart
    elif query_type in ['campaign_analysis', 'channel_analysis', 'ranking', 'comparison']:
        return create_vertical_bar_chart(df, dimension_col, metric_col)
    
    # Default: Vertical bar chart
    else:
        return create_vertical_bar_chart(df, dimension_col, metric_col)


def create_line_chart(df: pd.DataFrame, x_col: str, y_col: str, query_type: str) -> go.Figure:
    """Create line chart for time-series data"""
    
    # Create time label based on query type
    if query_type == 'time_series_monthly' and 'year' in df.columns and 'month' in df.columns:
        # Create YYYY-MM format for better display
        df = df.copy()
        df['time_label'] = df['year'].astype(str) + '-' + df['month'].astype(str).str.zfill(2)
        x_col = 'time_label'
    
    fig = px.line(
        df, 
        x=x_col, 
        y=y_col,
        markers=True,
        template="plotly_white"
    )
    
    fig.update_traces(
        line=dict(width=3, color='#1f77b4'),
        marker=dict(size=8)
    )
    
    fig.update_layout(
        xaxis_title=format_axis_label(x_col),
        yaxis_title=format_axis_label(y_col),
        hovermode='x unified',
        showlegend=False
    )
    
    return fig


def create_horizontal_bar_chart(df: pd.DataFrame, y_col: str, x_col: str) -> go.Figure:
    """Create horizontal bar chart (for SKUs with long names)"""
    
    # Limit to top 15 for readability
    df_plot = df.head(15).copy()
    
    fig = px.bar(
        df_plot,
        x=x_col,
        y=y_col,
        orientation='h',
        template="plotly_white"
    )
    
    fig.update_traces(marker_color='#1f77b4')
    
    fig.update_layout(
        xaxis_title=format_axis_label(x_col),
        yaxis_title=format_axis_label(y_col),
        yaxis={'categoryorder': 'total ascending'},  # Sort by value
        showlegend=False
    )
    
    return fig


def create_vertical_bar_chart(df: pd.DataFrame, x_col: str, y_col: str) -> go.Figure:
    """Create vertical bar chart (default for most analyses)"""
    
    # Limit to top 15 for readability
    df_plot = df.head(15).copy()
    
    fig = px.bar(
        df_plot,
        x=x_col,
        y=y_col,
        template="plotly_white"
    )
    
    fig.update_traces(marker_color='#1f77b4')
    
    fig.update_layout(
        xaxis_title=format_axis_label(x_col),
        yaxis_title=format_axis_label(y_col),
        showlegend=False
    )
    
    return fig


def create_scatter_plot(df: pd.DataFrame, x_col: str, y_col: str) -> go.Figure:
    """Create scatter plot for correlation analysis"""
    
    fig = px.scatter(
        df,
        x=x_col,
        y=y_col,
        template="plotly_white",
        trendline="ols"  # Add trend line
    )
    
    fig.update_traces(marker=dict(size=10, opacity=0.6))
    
    fig.update_layout(
        xaxis_title=format_axis_label(x_col),
        yaxis_title=format_axis_label(y_col),
        showlegend=False
    )
    
    return fig


def format_axis_label(col_name: str) -> str:
    """Format column name for axis label"""
    # Special cases
    special_cases = {
        'sku': 'SKU',
        'roi': 'ROI',
        'ctr': 'CTR',
        'cvr': 'CVR',
        'aov': 'AOV',
        'id': 'ID'
    }
    
    # Replace underscores with spaces and title case
    formatted = col_name.replace('_', ' ').title()
    
    # Apply special cases
    for key, value in special_cases.items():
        formatted = formatted.replace(key.title(), value)
    
    return formatted
