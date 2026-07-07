import plotly.graph_objects as go


# --------------------------------------------------
# DONUT CHART
# --------------------------------------------------
def create_probability_chart(spam_prob, ham_prob):

    fig = go.Figure(
        data=[
            go.Pie(
                labels=["Spam", "Ham"],
                values=[spam_prob, ham_prob],
                hole=0.65,
                textinfo="label+percent",
                marker=dict(
                    colors=["#FF4B4B", "#00CC96"]
                )
            )
        ]
    )

    fig.update_layout(
        title="Spam vs Ham Probability",
        template="plotly_dark",
        height=400,
        margin=dict(l=20, r=20, t=60, b=20),
        showlegend=True
    )

    return fig


# --------------------------------------------------
# CONFIDENCE GAUGE
# --------------------------------------------------
def create_confidence_gauge(confidence):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=confidence,
            number={"suffix": "%"},
            title={"text": "Prediction Confidence"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#4CAF50"},
                "steps": [
                    {"range": [0, 40], "color": "#ff4b4b"},
                    {"range": [40, 70], "color": "#FFC107"},
                    {"range": [70, 100], "color": "#4CAF50"},
                ],
            },
        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=350,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    return fig