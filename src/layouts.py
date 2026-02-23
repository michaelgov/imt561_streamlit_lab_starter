import pandas as pd
import streamlit as st

from src.charts import plot_response_hist, plot_borough_bar


def header_metrics(df: pd.DataFrame) -> None:
    """Rendering header metrics. Placeholder values are intentional."""
    c1, c2, c3 = st.columns(3)

    # TODO (IN-CLASS): Replace these placeholders with real metrics from df
    # Suggestions:
    # - Total complaints (len(df))
    # - Median response time
    # - % from Web vs Phone vs App (pick one)
    with c1:
        st.metric("Total complaints", len(df))
    with c2:
        st.metric("Median response (days)", df['response_time_days'].median().round(2))
    with c3:
        st.metric("Most common complaint", df['complaint_type'].mode()[0])


def body_layout_tabs(df: pd.DataFrame) -> None:
    """Tabs layout with 3 default tabs."""
    t1, t2, t3 = st.tabs(["Distribution", "By Borough", "Table"])

    with t1:
        st.subheader("Response Time Distribution")
        plot_response_hist(df)
        st.write("From this chart, we can see that common response times for complaints usually are within 3-7 days.")

    with t2:
        st.subheader("Median Response Time by Borough")
        plot_borough_bar(df)

        # TODO (IN-CLASS): Add a second view here (e.g., count by borough)
        st.subheader("Count by Borough")
        counts = df["borough"].value_counts().sort_values()
        st.bar_chart(counts)

    with t3:
        st.subheader("Filtered Rows")
        st.dataframe(df, use_container_width=True, height=480)
        # TODO (OPTIONAL): Add st.download_button to export filtered rows
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download the filtered rows",
            data=csv,
            file_name="filtered_data.csv",
            mime='text/csv',
        )
