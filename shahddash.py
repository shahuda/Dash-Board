import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html
import dash_bootstrap_components as dbc

# Load and preprocess the data
DF = pd.read_csv("KaggleV2-May-2016.csv")
DF.columns = DF.columns.str.lower()
DF.rename(columns={"no-show": "no_show"}, inplace=True)
DF["scheduledday"] = pd.to_datetime(DF["scheduledday"])
DF["appointmentday"] = pd.to_datetime(DF["appointmentday"])
DF["days_diff"] = (DF["appointmentday"] - DF["scheduledday"]).dt.days
DF["no_show"] = DF["no_show"].map({"No": "Showed Up", "Yes": "Didn't Show Up"})

# Stats
total_patients = DF.shape[0]
showed_up = DF[DF["no_show"] == "Showed Up"].shape[0]
didnt_show = DF[DF["no_show"] == "Didn't Show Up"].shape[0]
avg_age = round(DF["age"].mean(), 1)

# Color palette for charts
custom_colors = ["#708090", "#87CEFA", "#FF69B4"]  # رمادي - أزرق هادي - بينك

# Graphs
fig1 = px.histogram(DF, x="gender", color="no_show", barmode="group", title="Attendance by Gender", color_discrete_sequence=custom_colors)
fig2 = px.histogram(DF, x="age", color="no_show", nbins=40, title="Attendance by Age", color_discrete_sequence=custom_colors)
fig3 = px.histogram(DF, x="neighbourhood", color="no_show", barmode="group", title="Attendance by Neighbourhood", color_discrete_sequence=custom_colors)
fig4 = px.histogram(DF, x="days_diff", color="no_show", nbins=30, title="Attendance by Waiting Days", color_discrete_sequence=custom_colors)
fig5 = px.histogram(DF, x="scholarship", color="no_show", barmode="group", title="Attendance by Scholarship", color_discrete_sequence=custom_colors)
fig6 = px.histogram(DF, x="sms_received", color="no_show", barmode="group", title="Attendance by SMS Received", color_discrete_sequence=custom_colors)

# Initialize the app
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Medical Appointments Dashboard"

card_style = {
    "backgroundColor": "#dcdcdc",  # رمادي فاتح
    "color": "#C71585",  # بينك غامق
    "borderRadius": "12px",
    "padding": "15px",
    "boxShadow": "0px 4px 8px rgba(0,0,0,0.3)",
    "textAlign": "center"
}

app.layout = dbc.Container([
    html.H1("Medical Appointments Dashboard", style={
        "textAlign": "center",
        "fontWeight": "bold",
        "color": "#C71585",
        "marginBottom": "30px"
    }),

    # Statistics Cards
    dbc.Row([
        dbc.Col(dbc.Card([html.H4("Total Patients"), html.H2(f"{total_patients}")], style=card_style), md=4),
        dbc.Col(dbc.Card([html.H4("Showed Up"), html.H2(f"{showed_up}")], style=card_style), md=4),
        dbc.Col(dbc.Card([html.H4("Didn't Show Up"), html.H2(f"{didnt_show}")], style=card_style), md=4),
    ], className="mb-4"),

    # First Row of Graphs
    dbc.Row([
        dbc.Col(dcc.Graph(figure=fig1), md=6),
        dbc.Col(dcc.Graph(figure=fig2), md=6),
    ]),

    # Second Row of Graphs
    dbc.Row([
        dbc.Col(dcc.Graph(figure=fig3), md=6),
        dbc.Col(dcc.Graph(figure=fig4), md=6),
    ]),

    # Third Row of Graphs
    dbc.Row([
        dbc.Col(dcc.Graph(figure=fig5), md=6),
        dbc.Col(dcc.Graph(figure=fig6), md=6),
    ])

], fluid=True, style={"backgroundColor": "#f5f5f5"})  # رمادي باهت كخلفية عامة

if __name__ == '__main__':
    app.run(debug=True)
