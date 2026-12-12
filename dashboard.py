import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import os

st.set_page_config(layout="wide")
DATA_FILE="results.csv" if os.path.exists("results.csv") else "demo_results.csv"
DEMO = DATA_FILE == "demo_results.csv"

st.markdown(
    "<h1 style='text-align: center;'> Website Uptime Monitor</h1>",
    unsafe_allow_html=True,
)
if DEMO:
    st.info("Demo mode: showing a snapshot of real monitoring data.The live monitor runs locally.")

def make_dial(title, value, height=250, subtitle=""):
    fig = go.Figure(go.Indicator(
        mode="gauge",
        value=value,
        title={"text": title, "font": {"size": 16}},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#00ff9c"},
            "steps": [
                {"range": [0, 90], "color": "#5c1a1a"},
                {"range": [90, 99], "color": "#5c4a1a"},
                {"range": [99, 100], "color": "#1a5c3a"},
            ],
        },
    ))
    fig.add_annotation(
        x=0.5, y=0.30, xref="paper", yref="paper",
        text=f"{value:.1f}%",
        showarrow=False,
        font={"size": 34, "color": "#e0e0e0"},
    )
    if subtitle:
        fig.add_annotation(
            x=0.5, y=0.08, xref="paper", yref="paper",
            text=subtitle,
            showarrow=False,
            font={"size": 16, "color": "#00c8ff"},
        )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "#e0e0e0"},
        height=height,
        margin={"t": 60, "b": 20, "l": 30, "r": 30},
    )
    return fig

@st.fragment(run_every=3)
def show_dashboard():
    #df = pd.read_csv("results.csv")
    df = pd.read_csv(DATA_FILE)
    df.columns = df.columns.str.lower()
    latest = df.groupby("url").tail(1)

    up = latest[latest["status"] == "UP"].copy()
    down = latest[latest["status"] == "DOWN"].copy()
    up["code"] = up["code"].astype(int)

    st.caption(f"Last check: {df['time'].iloc[-1]}")
    left, middle, right = st.columns([1.2, 3, 1.2])

    with left:
        with st.container(border=True):
            st.subheader(f"🟢 UP ({len(up)})")
            st.dataframe(
                up[["url", "code", "seconds"]],
                hide_index=True,
                column_config={
                    "url": "Site",
                    "code": "Code",
                    "seconds": st.column_config.ProgressColumn(
                        "Speed", min_value=0, max_value=10, format="%.2fs"
                    ),
                },
            )

    with middle:
        overall = (df["status"] == "UP").mean() * 100
        st.plotly_chart(make_dial("Overall uptime", overall, 320),
                        width="stretch", key="overall")
        cols = st.columns(2)
        for i, url in enumerate(df["url"].unique()):
            site = df[df["url"] == url]
            uptime = (site.tail(20)["status"] == "UP").mean() * 100
            speed = site["seconds"].iloc[-1]
            if site["status"].iloc[-1] == "UP":
                subtitle = f"⏱ {speed:.2f}s"
            else:
                subtitle = f"DOWN · waited {speed:.2f}s"
            name = url.replace("https://", "")
            with cols[i % 2]:
                st.plotly_chart(make_dial(name, uptime, subtitle=subtitle),
                                width="stretch", key=url)

    with right:
        with st.container(border=True):
            st.subheader(f"🔴 DOWN ({len(down)})")
            if down.empty:
                st.success("All sites are up")
            else:
                st.dataframe(
                    down[["url", "seconds", "time"]],
                    hide_index=True,
                    column_config={
                        "url": "Site",
                        "seconds": "Waited (s)",
                        "time": "Last checked",
                    },
                )

show_dashboard()