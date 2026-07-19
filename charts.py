import plotly.express as px
import pandas as pd


def skill_chart(skills):

    df=pd.DataFrame({

        "Skill":skills,

        "Value":[1]*len(skills)

    })

    fig=px.bar(

        df,

        x="Skill",

        y="Value"

    )

    fig.update_layout(

        height=350,

        showlegend=False

    )

    return fig