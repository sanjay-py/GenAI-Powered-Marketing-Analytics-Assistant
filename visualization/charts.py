import plotly.express as px

def plot_trend(df, grain):
    fig = px.line(df, x='time_period', y='total_revenue', 
                  title=f'Revenue Trend by {grain.capitalize()}',
                  markers=True, template='plotly_white')
    return fig

def plot_channel_performance(df):
    fig = px.bar(df, x='channel_name', y='revenue', color='roas',
                 title='Revenue and ROAS by Channel',
                 labels={'roas': 'ROAS (Return on Ad Spend)'},
                 template='plotly_white')
    return fig