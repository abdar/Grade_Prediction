from dash import Dash,html


app = Dash(__name__)

# @app.routes('/')
# def index():
#     return 'Eh Yohh!!'

app.layout = html.Div(
    children=[
        html.Div(
            children=[
                html.H1(
                    children="Eh Yoohh wassupp",
                    style={
                        "textAlign": "center",
                    },
                )
            ],
        )
    ]
)

if __name__=='__main__':
    app.run_server(debug=True)