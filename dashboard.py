import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px

# Initialize the Dash app
app = dash.Dash(__name__)

# Sample data
data = pd.DataFrame({
    "City": ["NY", "LA", "Chicago", "Houston"],
    "Fruit": ["Apples", "Oranges", "Bananas", "Apples"],
    "Sales": [120, 80, 150, 100]
})

# App layout
app.layout = html.Div([
    html.H1("Fruit Sales Dashboard"),

    dcc.Dropdown(
        id='fruit-filter',
        options=[{'label': fruit, 'value': fruit} for fruit in data['Fruit'].unique()],
        value='Apples',
        clearable=False
    ),

    dcc.Graph(id='sales-graph')
])

# Callback to update the graph
@app.callback(
    Output('sales-graph', 'figure'),
    Input('fruit-filter', 'value')
)
def update_graph(selected_fruit):
    filtered = data[data["Fruit"] == selected_fruit]
    fig = px.bar(filtered, x="City", y="Sales", color="Fruit", title=f"Sales for {selected_fruit}")
    return fig

# Run the app (Updated method)
if __name__ == '__main__':
    app.run(debug=True)