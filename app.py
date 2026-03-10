import streamlit as st
import plotly.express as px
import pandas as pd
from llm.sql_generator import generate_sql
from analytics.redshift_manager import run_query
from analytics.metric_calculator import calculate_comprehensive_metrics, format_metric_value, extract_requested_metrics
from analytics.query_classifier import detect_query_type, get_visualization_config, get_kpi_display_mode
from visualization.chart_factory import create_chart
from analytics.logger_config import get_logger

# Initialize logger
logger = get_logger(__name__)

def format_column_name(col_name):
    """Convert database column names to user-friendly display names"""
    special_cases = {
        'sku': 'SKU',
        'roi': 'ROI',
        'ctr': 'CTR',
        'cvr': 'CVR',
        'aov': 'AOV',
        'id': 'ID'
    }
    
    formatted = col_name.replace('_', ' ').title()
    
    for key, value in special_cases.items():
        formatted = formatted.replace(key.title(), value)
    
    return formatted

st.set_page_config(page_title="GenAI Marketing Assistant", layout="wide")

st.title("📊 GenAI Marketing Analytics Assistant")
st.markdown("Ask questions like: *'Show me monthly revenue trends'* or *'Which channels are most efficient?'*")

user_input = st.text_input("Enter your analytical question:", "")

if user_input:
    try:
        logger.info(f"User query: {user_input}")
        
        with st.spinner("🤖 Llama 3.2 is analyzing your question..."):
            # Generate SQL query
            logger.info("Generating SQL query...")
            generated_sql = generate_sql(user_input)
            logger.info(f"SQL generated successfully. Query length: {len(generated_sql)} characters")
            
            # Execute query
            logger.info("Executing query against Redshift...")
            df = run_query(generated_sql)
            logger.info(f"Query executed. Rows returned: {len(df)}, Columns: {list(df.columns)}")
            
            if not df.empty:
                # Detect query type and get configuration
                query_type, metadata = detect_query_type(df, user_input)
                viz_config = get_visualization_config(query_type, metadata)
                kpi_mode = get_kpi_display_mode(query_type)
                
                logger.info(f"Detected query type: {query_type}, KPI mode: {kpi_mode}")
                
                # Check if user requested specific metrics
                requested_metrics = extract_requested_metrics(user_input)
                
                # SECTION 1: Key Performance Metrics
                st.markdown("### 💡 Key Performance Metrics")
                
                if kpi_mode == 'all_kpis':
                    # Executive Summary or Channel Analysis: Show all KPIs
                    logger.info("Displaying all KPIs (executive summary mode)")
                    metrics = calculate_comprehensive_metrics(df)
                    
                    if requested_metrics:
                        logger.info(f"User requested specific metrics: {requested_metrics}")
                        metrics = {k: v for k, v in metrics.items() if k in requested_metrics}
                    
                    # Display metrics in a grid (4 columns per row)
                    if metrics:
                        metric_items = list(metrics.items())
                        num_cols = 4
                        
                        for i in range(0, len(metric_items), num_cols):
                            cols = st.columns(num_cols)
                            for j, (metric_name, metric_value) in enumerate(metric_items[i:i+num_cols]):
                                with cols[j]:
                                    formatted_value = format_metric_value(metric_name, metric_value)
                                    st.metric(label=metric_name, value=formatted_value)
                        logger.info(f"Displayed {len(metrics)} metrics in grid layout")
                
                elif kpi_mode == 'top_performer':
                    # Ranking/Campaign/SKU Analysis: Show top performer
                    logger.info("Displaying top performer")
                    top_row = df.iloc[0]
                    
                    dimension_col = metadata.get('dimension_column', df.columns[0])
                    top_entity = top_row[dimension_col]
                    
                    st.markdown(f"**🏆 Top Performer: {top_entity}**")
                    
                    # Show metrics for top performer
                    metric_cols = st.columns(4)
                    col_idx = 0
                    for metric in ['revenue', 'spend', 'conversions', 'clicks']:
                        if metric in df.columns:
                            with metric_cols[col_idx]:
                                value = top_row[metric]
                                formatted_value = format_metric_value(metric.title(), value)
                                st.metric(label=metric.title(), value=formatted_value)
                            col_idx += 1
                    logger.info(f"Displayed top performer: {top_entity}")
                
                elif kpi_mode == 'trend_indicator':
                    # Time-Series: Show trend indicators (simplified - no trend emoji)
                    logger.info("Displaying trend indicators")
                    
                    # Calculate total and trend
                    metric_cols = metadata.get('metric_columns', [])
                    primary_metric = metric_cols[0] if metric_cols else df.columns[1]
                    
                    total_value = df[primary_metric].sum()
                    
                    # Determine percentage change
                    if len(df) >= 2:
                        first_value = df[primary_metric].iloc[0]
                        last_value = df[primary_metric].iloc[-1]
                        pct_change = ((last_value - first_value) / first_value * 100) if first_value != 0 else 0
                    else:
                        pct_change = 0
                    
                    # Display trend KPIs (simplified - removed trend indicator)
                    cols = st.columns(2)
                    with cols[0]:
                        st.metric(
                            label=f"Total {format_column_name(primary_metric)}", 
                            value=format_metric_value(primary_metric.title(), total_value)
                        )
                    with cols[1]:
                        st.metric(label="Change", value=f"{pct_change:+.1f}%")
                    
                    logger.info(f"Displayed trend - Change: {pct_change:.1f}%")
                
                elif kpi_mode == 'top_three':
                    # Ranking: Show top 3 performers
                    logger.info("Displaying top 3 performers")
                    
                    dimension_col = metadata.get('dimension_column', df.columns[0])
                    metric_cols_list = metadata.get('metric_columns', [])
                    primary_metric = metric_cols_list[0] if metric_cols_list else df.columns[1]
                    
                    st.markdown("**🏆 Top 3 Performers**")
                    
                    top_3 = df.head(3)
                    cols = st.columns(3)
                    
                    for idx, (_, row) in enumerate(top_3.iterrows()):
                        with cols[idx]:
                            entity_name = row[dimension_col]
                            value = row[primary_metric]
                            formatted_value = format_metric_value(primary_metric.title(), value)
                            
                            medal = ["🥇", "🥈", "🥉"][idx]
                            st.metric(label=f"{medal} {entity_name}", value=formatted_value)
                    
                    logger.info("Displayed top 3 performers")
                
                # SECTION 2: Source Data (Always shown)
                st.markdown("---")
                st.markdown("### 📋 Source Data")
                
                # Prepare table data
                try:
                    # Create a clean copy of the dataframe for display
                    df_display = df.copy()
                    
                    # Reset index completely
                    df_display = df_display.reset_index(drop=True)
                    
                    # Clean column names
                    df_display.columns = [str(col).strip() for col in df_display.columns]
                    
                    # Filter columns based on user request (only for executive summary)
                    if query_type == 'executive_summary' and requested_metrics:
                        # Keep dimension columns (non-metric columns like channel_id, channel_name, date, etc.)
                        dimension_cols = [col for col in df_display.columns if col.lower() not in 
                                         ['revenue', 'spend', 'impressions', 'clicks', 'conversions', 
                                          'total_revenue', 'total_spend', 'total_impressions', 'total_clicks', 'total_conversions']]
                        
                        # Keep only requested metric columns (case-insensitive match)
                        metric_cols = [col for col in df_display.columns if any(
                            metric.lower() in col.lower() or col.lower() in metric.lower() 
                            for metric in requested_metrics
                        )]
                        
                        # Combine dimension + requested metric columns
                        columns_to_show = dimension_cols + metric_cols
                        df_display = df_display[columns_to_show]
                        logger.info(f"Filtered table to show only requested columns: {columns_to_show}")
                    
                    # Format column names for better display
                    def format_column_name_table(col_name):
                        """Convert database column names to user-friendly display names"""
                        # Special cases for common abbreviations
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
                    
                    # Apply formatting to column names
                    df_display.columns = [format_column_name_table(col) for col in df_display.columns]
                    
                    logger.info(f"Displaying data table with shape: {df_display.shape}, columns: {list(df_display.columns)}")
                    
                    # Use st.dataframe for interactive table (instead of static st.table)
                    st.dataframe(df_display, use_container_width=True, hide_index=True)
                    logger.info("Data table displayed successfully")
                except Exception as table_error:
                    logger.error(f"Error displaying data table: {str(table_error)}", exc_info=True)
                    st.error(f"Unable to display data table: {str(table_error)}")
                
                # SECTION 3: Optional Chart Visualization (Pre-generated, toggle with expander)
                show_chart = viz_config['show_chart']
                if show_chart:
                    # Pre-generate chart (happens once during data processing)
                    logger.info(f"Pre-generating {viz_config['chart_type']} chart...")
                    fig = create_chart(df, query_type, metadata)
                    logger.info("Chart pre-generated successfully")
                    
                    # Use expander for instant toggle (no regeneration)
                    with st.expander("📊 Show Chart Visualization", expanded=False):
                        st.plotly_chart(fig, use_container_width=True)
                        logger.info("Chart visualization displayed")
            else:
                st.warning("⚠️ Query returned no data.")
                logger.warning("Query returned empty result set")
                    
    except Exception as e:
        error_msg = f"Error processing query: {str(e)}"
        st.error(f"❌ {error_msg}")
        logger.error(error_msg, exc_info=True)

# Sidebar for metadata
st.sidebar.info("**Connected to Redshift**\n\nSchema: `sanjay`")