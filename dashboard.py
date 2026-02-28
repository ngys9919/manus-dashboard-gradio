import gradio as gr
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load data
df = pd.read_csv('/home/ubuntu/upload/bank_financial_mock_data.csv')

def get_kpis():
    latest = df.iloc[-1]
    prev = df.iloc[-2]
    
    def format_val(val, is_pct=False):
        if is_pct:
            return f"{val:.2f}%"
        return f"${val:,.2f}"

    kpis = [
        {"label": "Total Revenue", "value": format_val(latest['Total Revenue']), "delta": format_val(latest['Total Revenue'] - prev['Total Revenue'])},
        {"label": "Net Income", "value": format_val(latest['Net Income']), "delta": format_val(latest['Net Income'] - prev['Net Income'])},
        {"label": "Total Assets", "value": format_val(latest['Total Assets']), "delta": format_val(latest['Total Assets'] - prev['Total Assets'])},
        {"label": "ROE", "value": format_val(latest['ROE'], True), "delta": format_val(latest['ROE'] - prev['ROE'], True)},
    ]
    return kpis

def create_revenue_trend():
    fig = px.line(df, x='Period', y=['Total Revenue', 'Total Expenses', 'Net Income'],
                  title='Revenue, Expenses, and Net Income Trends',
                  labels={'value': 'Amount ($)', 'Period': 'Quarter'},
                  markers=True)
    fig.update_layout(legend_title_text='Metric')
    return fig

def create_balance_sheet_trend():
    fig = px.bar(df, x='Period', y=['Total Liabilities', 'Shareholders Equity'],
                 title='Balance Sheet Composition (Liabilities vs Equity)',
                 labels={'value': 'Amount ($)', 'Period': 'Quarter'},
                 barmode='stack')
    return fig

def create_kpi_trends():
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Period'], y=df['ROA'], name='ROA (%)', mode='lines+markers'))
    fig.add_trace(go.Scatter(x=df['Period'], y=df['ROE'], name='ROE (%)', mode='lines+markers'))
    fig.update_layout(title='Profitability Ratios (ROA & ROE)',
                      xaxis_title='Quarter',
                      yaxis_title='Percentage (%)')
    return fig

def create_efficiency_trend():
    fig = px.line(df, x='Period', y='Efficiency Ratio',
                  title='Efficiency Ratio Trend',
                  labels={'Efficiency Ratio': 'Ratio (%)', 'Period': 'Quarter'},
                  markers=True)
    return fig

with gr.Blocks(title="Bank Financial Dashboard (2020-2025)") as demo:
    gr.Markdown("# 🏦 Bank Financial Performance Dashboard")
    gr.Markdown("### Comprehensive analysis of financial health from 2020 to 2025")
    
    with gr.Row():
        kpis = get_kpis()
        for kpi in kpis:
            gr.Textbox(label=kpi['label'], value=kpi['value'], interactive=False)
            
    with gr.Tabs():
        with gr.TabItem("Profitability"):
            with gr.Row():
                gr.Plot(create_revenue_trend())
                gr.Plot(create_kpi_trends())
        
        with gr.TabItem("Balance Sheet"):
            with gr.Row():
                gr.Plot(create_balance_sheet_trend())
                gr.Plot(create_efficiency_trend())
                
        with gr.TabItem("Raw Data"):
            gr.Dataframe(df, interactive=False)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
