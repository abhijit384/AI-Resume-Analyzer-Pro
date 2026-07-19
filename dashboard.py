import plotly.graph_objects as go


def create_gauge(score):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,

            title={
                "text": "ATS Score"
            },

            gauge={
                "axis": {"range": [0,100]},

                "bar": {
                    "color":"royalblue"
                },

                "steps":[

                    {
                        "range":[0,50],
                        "color":"red"
                    },

                    {
                        "range":[50,75],
                        "color":"orange"
                    },

                    {
                        "range":[75,100],
                        "color":"green"
                    }

                ]
            }
        )
    )

    fig.update_layout(height=320)

    return fig