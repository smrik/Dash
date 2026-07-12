import dash
from dash import dcc, html, Input, Output
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
import json
from datetime import datetime, timedelta
import os

# Dashboard layout design
# The dashboard will have three main sections:
# 1. Macroeconomic Indicators
# 2. World Indices
# 3. Commodities

# Define color scheme
colors = {
    'background': '#F8F9FA',
    'text': '#212529',
    'primary': '#0D6EFD',
    'secondary': '#6C757D',
    'success': '#198754',
    'danger': '#DC3545',
    'warning': '#FFC107',
    'info': '#0DCAF0',
    'light': '#F8F9FA',
    'dark': '#212529',
    'grid': '#E9ECEF'
}

# Load data
def load_data():
    data = {}
    
    # Load macroeconomic indicators
    try:
        with open('data/macro_indicators_data.json', 'r') as f:
            data['macro'] = json.load(f)
    except Exception as e:
        print(f"Error loading macro data: {e}")
        data['macro'] = {}
    
    # Load indices data
    try:
        with open('data/indices_data.json', 'r') as f:
            data['indices'] = json.load(f)
    except Exception as e:
        print(f"Error loading indices data: {e}")
        data['indices'] = {}
    
    # Load commodities data
    try:
        with open('data/commodities_data.json', 'r') as f:
            data['commodities'] = json.load(f)
    except Exception as e:
        print(f"Error loading commodities data: {e}")
        data['commodities'] = {}
    
    # Load dashboard components
    try:
        with open('data/dashboard_components.json', 'r') as f:
            data['components'] = json.load(f)
    except Exception as e:
        print(f"Error loading components data: {e}")
        data['components'] = {}
    
    return data

# Initialize the Dash app
app = dash.Dash(__name__, 
                meta_tags=[{"name": "viewport", "content": "width=device-width, initial-scale=1"}],
                external_stylesheets=['https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css'])

app.title = "Trading Dashboard"

# Define the layout
app.layout = html.Div([
    # Header
    html.Div([
        html.H1("Trading Dashboard", className="display-4 text-center p-3"),
        html.P("Daily overview of macroeconomic indicators and market movements", 
               className="lead text-center mb-4"),
        html.Hr()
    ], className="container"),
    
    # Main content
    html.Div([
        # Macroeconomic Indicators Section
        html.Div([
            html.H2("Macroeconomic Indicators", className="mb-4"),
            html.Div([
                # GDP Growth
                html.Div([
                    html.Div([
                        html.H4("GDP Growth (annual %)", className="card-title"),
                        html.Div(id="gdp-value", className="display-6 text-primary"),
                        dcc.Graph(id="gdp-chart")
                    ], className="card-body")
                ], className="card shadow-sm mb-4"),
                
                # Inflation
                html.Div([
                    html.Div([
                        html.H4("Inflation Rate (annual %)", className="card-title"),
                        html.Div(id="inflation-value", className="display-6 text-primary"),
                        dcc.Graph(id="inflation-chart")
                    ], className="card-body")
                ], className="card shadow-sm mb-4"),
                
                # Unemployment
                html.Div([
                    html.Div([
                        html.H4("Unemployment Rate (%)", className="card-title"),
                        html.Div(id="unemployment-value", className="display-6 text-primary"),
                        dcc.Graph(id="unemployment-chart")
                    ], className="card-body")
                ], className="card shadow-sm mb-4")
            ])
        ], className="container mb-5"),
        
        # World Indices Section
        html.Div([
            html.H2("World Indices", className="mb-4"),
            html.Div([
                html.Div([
                    dcc.Graph(id="indices-chart")
                ], className="card shadow-sm mb-4"),
                
                html.Div([
                    html.Div([
                        html.H4("Daily Change (%)", className="card-title"),
                        html.Div(id="indices-table", className="table-responsive")
                    ], className="card-body")
                ], className="card shadow-sm mb-4")
            ])
        ], className="container mb-5"),
        
        # Commodities Section
        html.Div([
            html.H2("Commodities", className="mb-4"),
            html.Div([
                html.Div([
                    dcc.Graph(id="commodities-chart")
                ], className="card shadow-sm mb-4"),
                
                html.Div([
                    html.Div([
                        html.H4("Daily Change (%)", className="card-title"),
                        html.Div(id="commodities-table", className="table-responsive")
                    ], className="card-body")
                ], className="card shadow-sm mb-4")
            ])
        ], className="container mb-5"),
        
        # Data refresh section
        html.Div([
            html.Hr(),
            html.P(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 
                   className="text-muted text-center"),
            html.Button("Refresh Data", id="refresh-button", className="btn btn-primary d-block mx-auto mb-4")
        ], className="container")
    ]),
    
    # Store data in hidden div
    html.Div(id='data-store', style={'display': 'none'})
])

# Callback to load data
@app.callback(
    Output('data-store', 'children'),
    Input('refresh-button', 'n_clicks')
)
def update_data_store(n_clicks):
    data = load_data()
    return json.dumps(data)

# Callback for GDP chart
@app.callback(
    [Output('gdp-value', 'children'),
     Output('gdp-chart', 'figure')],
    Input('data-store', 'children')
)
def update_gdp_chart(json_data):
    if not json_data:
        return "No data", {}
    
    data = json.loads(json_data)
    macro_data = data.get('macro', {})
    
    # Get GDP data for GDPA (new series ID from FRED)
    gdp_series_id = "GDPA"
    gdp_data = macro_data.get(gdp_series_id, {})
    
    if not gdp_data or 'data' not in gdp_data:
        return "No data", {}
    
    # Extract dates and values
    dates = []
    values = []
    
    data_points = gdp_data['data']
    for date_str, value in data_points.items():
        if value is not None:
            dates.append(datetime.strptime(date_str, '%Y-%m-%d'))
            values.append(value)
    
    # Sort by date
    dates_values = sorted(zip(dates, values), key=lambda x: x[0])
    dates = [d for d, v in dates_values]
    values = [v for d, v in dates_values]
    
    # Get latest value
    latest_value = f"{values[-1]:.2f}%" if values else "N/A"
    
    # Create figure
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates,
        y=values,
        mode='lines+markers',
        name='GDP Growth',
        line=dict(color=colors['primary'], width=2),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title="Annual GDP Growth Rate",
        xaxis_title="Year",
        yaxis_title="Growth Rate (%)",
        plot_bgcolor=colors['light'],
        paper_bgcolor=colors['light'],
        font=dict(color=colors['text']),
        margin=dict(l=40, r=40, t=40, b=40),
        hovermode="x unified"
    )
    
    fig.update_xaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid']
    )
    
    fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid'],
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor=colors['secondary']
    )
    
    return latest_value, fig

# Callback for Inflation chart
@app.callback(
    [Output('inflation-value', 'children'),
     Output('inflation-chart', 'figure')],
    Input('data-store', 'children')
)
def update_inflation_chart(json_data):
    if not json_data:
        return "No data", {}
    
    data = json.loads(json_data)
    macro_data = data.get('macro', {})
    
    # Get Inflation data for CPIAUCNS
    inflation_series_id = "CPIAUCNS"
    inflation_data = macro_data.get(inflation_series_id, {})
    
    if not inflation_data or 'data' not in inflation_data:
        return "No data", {}
        
    # Extract dates and values
    dates = []
    values = []
    
    data_points = inflation_data['data']
    for date_str, value in data_points.items():
        if value is not None:
            dates.append(datetime.strptime(date_str, '%Y-%m-%d'))
            values.append(value)
            
    # Sort by date
    dates_values = sorted(zip(dates, values), key=lambda x: x[0])
    dates = [d for d, v in dates_values]
    values = [v for d, v in dates_values]
    
    # Get latest value
    latest_value = f"{values[-1]:.2f}%" if values else "N/A"
    
    # Create figure
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates,
        y=values,
        mode='lines+markers',
        name='Inflation Rate',
        line=dict(color=colors['danger'], width=2),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title="Monthly Inflation Rate",
        xaxis_title="Date",
        yaxis_title="Inflation Rate (%)",
        plot_bgcolor=colors['light'],
        paper_bgcolor=colors['light'],
        font=dict(color=colors['text']),
        margin=dict(l=40, r=40, t=40, b=40),
        hovermode="x unified"
    )
    
    fig.update_xaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid']
    )
    
    fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid'],
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor=colors['secondary']
    )
    
    return latest_value, fig

# Callback for Unemployment chart
@app.callback(
    [Output('unemployment-value', 'children'),
     Output('unemployment-chart', 'figure')],
    Input('data-store', 'children')
)
def update_unemployment_chart(json_data):
    if not json_data:
        return "No data", {}
        
    data = json.loads(json_data)
    macro_data = data.get('macro', {})
    
    # Get Unemployment data for UNRATE
    unemployment_series_id = "UNRATE"
    unemployment_data = macro_data.get(unemployment_series_id, {})
    
    if not unemployment_data or 'data' not in unemployment_data:
        return "No data", {}
        
    # Extract dates and values
    dates = []
    values = []
    
    data_points = unemployment_data['data']
    for date_str, value in data_points.items():
        if value is not None:
            dates.append(datetime.strptime(date_str, '%Y-%m-%d'))
            values.append(value)
            
    # Sort by date
    dates_values = sorted(zip(dates, values), key=lambda x: x[0])
    dates = [d for d, v in dates_values]
    values = [v for d, v in dates_values]
    
    # Get latest value
    latest_value = f"{values[-1]:.2f}%" if values else "N/A"
    
    # Create figure
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates,
        y=values,
        mode='lines+markers',
        name='Unemployment Rate',
        line=dict(color=colors['warning'], width=2),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title="Monthly Unemployment Rate",
        xaxis_title="Date",
        yaxis_title="Unemployment Rate (%)",
        plot_bgcolor=colors['light'],
        paper_bgcolor=colors['light'],
        font=dict(color=colors['text']),
        margin=dict(l=40, r=40, t=40, b=40),
        hovermode="x unified"
    )
    
    fig.update_xaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid']
    )
    
    fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid'],
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor=colors['secondary']
    )
    
    return latest_value, fig

# Callback for Indices chart
@app.callback(
    [Output('indices-chart', 'figure'),
     Output('indices-table', 'children')],
    Input('data-store', 'children')
)
def update_indices_chart(json_data):
    if not json_data:
        return {}, html.P("No data available")
    
    data = json.loads(json_data)
    indices_data = data.get('indices', {})
    components = data.get('components', {})
    
    if not indices_data or not components:
        return {}, html.P("No data available")
    
    # Prepare data for chart
    fig = go.Figure()
    
    # Prepare data for table
    table_data = []
    
    for index in components.get('indices', []):
        symbol = index['symbol']
        name = index['name']
        
        if symbol in indices_data:
            # Get data for this index
            index_data = indices_data[symbol]
            
            # Convert to dataframe-like structure
            dates = []
            closes = []
            
            for date_str, values in index_data.items():
                dates.append(date_str)
                closes.append(values['Close'])
            
            # Sort by date
            dates_closes = sorted(zip(dates, closes), key=lambda x: x[0])
            dates = [d for d, c in dates_closes]
            closes = [c for d, c in dates_closes]
            
            # Normalize to percentage change from first day
            if closes:
                base_value = closes[0]
                pct_changes = [(c / base_value - 1) * 100 for c in closes]
                
                # Add trace to chart
                fig.add_trace(go.Scatter(
                    x=dates,
                    y=pct_changes,
                    mode='lines',
                    name=name,
                    hovertemplate='%{x}<br>%{y:.2f}%<extra></extra>'
                ))
                
                # Calculate daily change for table
                if len(closes) >= 2:
                    latest_close = closes[-1]
                    prev_close = closes[-2]
                    daily_change = (latest_close / prev_close - 1) * 100
                    
                    table_data.append({
                        'name': name,
                        'latest': latest_close,
                        'change': daily_change
                    })
    
    # Update chart layout
    fig.update_layout(
        title="Indices Performance (% Change)",
        xaxis_title="Date",
        yaxis_title="Change (%)",
        plot_bgcolor=colors['light'],
        paper_bgcolor=colors['light'],
        font=dict(color=colors['text']),
        margin=dict(l=40, r=40, t=40, b=40),
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    fig.update_xaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid']
    )
    
    fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid'],
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor=colors['secondary']
    )
    
    # Create table
    table = html.Table([
        html.Thead(
            html.Tr([
                html.Th("Index"),
                html.Th("Latest"),
                html.Th("Daily Change")
            ])
        ),
        html.Tbody([
            html.Tr([
                html.Td(item['name']),
                html.Td(f"{item['latest']:.2f}"),
                html.Td([
                    f"{item['change']:.2f}%",
                    html.I(className=f"fas fa-arrow-{'up' if item['change'] >= 0 else 'down'} ms-2",
                           style={'color': colors['success'] if item['change'] >= 0 else colors['danger']})
                ])
            ]) for item in table_data
        ])
    ], className="table table-striped")
    
    return fig, table

# Callback for Commodities chart
@app.callback(
    [Output('commodities-chart', 'figure'),
     Output('commodities-table', 'children')],
    Input('data-store', 'children')
)
def update_commodities_chart(json_data):
    if not json_data:
        return {}, html.P("No data available")
    
    data = json.loads(json_data)
    commodities_data = data.get('commodities', {})
    components = data.get('components', {})
    
    if not commodities_data or not components:
        return {}, html.P("No data available")
    
    # Prepare data for chart
    fig = go.Figure()
    
    # Prepare data for table
    table_data = []
    
    for commodity in components.get('commodities', []):
        symbol = commodity['symbol']
        name = commodity['name']
        
        if symbol in commodities_data:
            # Get data for this commodity
            commodity_data = commodities_data[symbol]
            
            # Convert to dataframe-like structure
            dates = []
            closes = []
            
            for date_str, values in commodity_data.items():
                dates.append(date_str)
                closes.append(values['Close'])
            
            # Sort by date
            dates_closes = sorted(zip(dates, closes), key=lambda x: x[0])
            dates = [d for d, c in dates_closes]
            closes = [c for d, c in dates_closes]
            
            # Normalize to percentage change from first day
            if closes:
                base_value = closes[0]
                pct_changes = [(c / base_value - 1) * 100 for c in closes]
                
                # Add trace to chart
                fig.add_trace(go.Scatter(
                    x=dates,
                    y=pct_changes,
                    mode='lines',
                    name=name,
                    hovertemplate='%{x}<br>%{y:.2f}%<extra></extra>'
                ))
                
                # Calculate daily change for table
                if len(closes) >= 2:
                    latest_close = closes[-1]
                    prev_close = closes[-2]
                    daily_change = (latest_close / prev_close - 1) * 100
                    
                    table_data.append({
                        'name': name,
                        'latest': latest_close,
                        'change': daily_change
                    })
    
    # Update chart layout
    fig.update_layout(
        title="Commodities Performance (% Change)",
        xaxis_title="Date",
        yaxis_title="Change (%)",
        plot_bgcolor=colors['light'],
        paper_bgcolor=colors['light'],
        font=dict(color=colors['text']),
        margin=dict(l=40, r=40, t=40, b=40),
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    fig.update_xaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid']
    )
    
    fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor=colors['grid'],
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor=colors['secondary']
    )
    
    # Create table
    table = html.Table([
        html.Thead(
            html.Tr([
                html.Th("Commodity"),
                html.Th("Latest"),
                html.Th("Daily Change")
            ])
        ),
        html.Tbody([
            html.Tr([
                html.Td(item['name']),
                html.Td(f"{item['latest']:.2f}"),
                html.Td([
                    f"{item['change']:.2f}%",
                    html.I(className=f"fas fa-arrow-{'up' if item['change'] >= 0 else 'down'} ms-2",
                           style={'color': colors['success'] if item['change'] >= 0 else colors['danger']})
                ])
            ]) for item in table_data
        ])
    ], className="table table-striped")
    
    return fig, table

# Run the app
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=8050)
