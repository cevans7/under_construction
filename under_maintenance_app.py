import dash
import dash_bootstrap_components as dbc
from dash import Dash, html, dcc, callback, State, ALL

##############################################################################
############################################################################## 
# ------------------------------ PAGES TABS ----------------------------------
# app
app = Dash(__name__)
server = app.server

app.index_string = """
<!DOCTYPE html>
    <html>
        <head>
            <!-- Global site tag (gtag.js) - Google Analytics -->
            <script async src="https://www.googletagmanager.com/gtag/js?id=G-K53TYZBM24"></script>
            <script src='/assets/google_analytics_tag.js'></script>
            {%metas%}
            <title>{%title%}</title>
            {%favicon%}
            {%css%}
        </head>
        <body>
            {%app_entry%}
            <footer>
                {%config%}
                {%scripts%}
                {%renderer%}
            </footer>
        </body>
    </html>
"""

##############################################################################
# ------------------------------ APP LAYOUT ----------------------------------
##############################################################################
app.layout=html.Div(
    className='main-container',
    children=[
        html.Img(
            src='/assets/under_construction.jpg',
            className='under-construction'
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True,port=8000)