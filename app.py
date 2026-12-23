
import streamlit as st
import pandas as pd
from src.matcher import detect_duplicates

st.set_page_config(
    page_title="Duplicate Listing Finder",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Duplicate Listing Finder")
st.write(
    "Identify duplicate products across marketplace seller listings "
    "using text similarity and intelligent grouping."
)

st.divider()

st.subheader("Upload Product Dataset")

uploaded_file = st.file_uploader(
    "Upload a CSV file containing product listings",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        required_columns = [
            "id", "brand", "category", "title", "details"
        ]

        missing = [
            col for col in required_columns if col not in df.columns
        ]

        if missing:
            st.error(f"Missing required columns: {missing}")

        else:
            st.success(f"Successfully loaded {len(df)} listings.")

            st.subheader("Dataset Preview")
            st.dataframe(df.head(10), use_container_width=True)

            if st.button("🔍 Find Duplicate Products", type="primary"):

                with st.spinner("Analyzing product listings..."):

                    results = detect_duplicates(
                        df.copy(),
                        threshold=0.72
                    )

                    confidence = results.attrs.get(
                        "average_confidence", 0
                    )

                    review = df.merge(results, on="id")

                    duplicate_groups = review.groupby(
                        "group_id"
                    ).filter(lambda group: len(group) > 1)

                    group_sizes = results.groupby(
                        "group_id"
                    ).size()

                    distinct_products = len(group_sizes)

                    duplicate_count = int(
                        (group_sizes > 1).sum()
                    )

                    st.session_state["results"] = results
                    st.session_state["review"] = (
                        duplicate_groups.sort_values(
                            ["group_id", "id"]
                        )
                    )
                    st.session_state["distinct"] = distinct_products
                    st.session_state["duplicates"] = duplicate_count
                    st.session_state["total"] = len(df)
                    st.session_state["confidence"] = confidence

            if "results" in st.session_state:

                st.divider()
                st.subheader("Matching Results")

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Total Listings",
                    st.session_state["total"]
                )

                col2.metric(
                    "Distinct Products",
                    st.session_state["distinct"]
                )

                col3.metric(
                    "Duplicate Groups",
                    st.session_state["duplicates"]
                )

                col4.metric(
                    "Average Match Similarity",
                    f"{st.session_state['confidence']}%"
                )

                st.subheader("Duplicate Product Groups")

                review = st.session_state["review"]

                if review.empty:
                    st.info("No duplicate groups found.")
                else:
                    group_options = sorted(
                        review["group_id"].unique()
                    )

                    selected_group = st.selectbox(
                        "Select a product group",
                        group_options
                    )

                    selected_products = review[
                        review["group_id"] == selected_group
                    ]

                    st.dataframe(
                        selected_products[
                            ["group_id", "id", "brand",
                             "category", "title"]
                        ],
                        use_container_width=True
                    )

                st.subheader("Download Reports")

                st.download_button(
                    "Download All Product Groups",
                    data=st.session_state["results"].to_csv(
                        index=False
                    ).encode("utf-8"),
                    file_name="groups.csv",
                    mime="text/csv"
                )

                st.download_button(
                    "Download Duplicate Listings",
                    data=review.to_csv(
                        index=False
                    ).encode("utf-8"),
                    file_name="duplicates_review.csv",
                    mime="text/csv"
                )

    except Exception as e:
        st.error(f"An error occurred: {e}")

else:
    st.info("Upload your product listings CSV file to get started.")

st.divider()
st.caption("Duplicate Listing Finder | Product Matching System")
