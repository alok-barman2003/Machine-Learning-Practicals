import streamlit as st

# --- Page Configuration (Optional) ---
st.set_page_config(
    page_title="Streamlit Menu Framework",
    page_icon="📊",
    layout="centered" # Can be "wide" or "centered"
)

# --- Define Content for Each Page ---

def home_page():
    st.title("🏡 Welcome to the Dashboard")
    st.write("""
        This is the home page of our Streamlit application.
        Use the sidebar to navigate to different sections.
    """)
    st.info("👈 Select a page from the sidebar to begin!")

def data_exploration_page():
    st.title("📊 Data Exploration")
    st.write("Explore your dataset here. You can add interactive plots, tables, and statistics.")
    st.markdown("---")
    st.subheader("Dataset Preview")
    # Example: Replace with actual data loading and display
    import pandas as pd
    data = {'Column A': [1, 2, 3, 4],
            'Column B': ['X', 'Y', 'Z', 'W'],
            'Column C': [10.5, 11.2, 9.8, 12.1]}
    df = pd.DataFrame(data)
    st.dataframe(df)

    st.subheader("Data Visualization")
    st.write("Add your charts here (e.g., histograms, scatter plots).")
    # Example: Simple chart
    st.line_chart(df['Column A'])


def model_insights_page():
    st.title("🧠 Model Insights")
    st.write("Dive deep into your model's performance, predictions, and explanations.")
    st.markdown("---")
    st.subheader("Performance Metrics")
    st.write("Accuracy: 92.5%")
    st.write("Precision: 88.0%")
    st.write("Recall: 95.0%")

    st.subheader("Feature Importance")
    st.image("https://www.streamlit.io/images/brand/streamlit-logo-primary-colormark-darktext.svg",
             caption="Example: Placeholder for Feature Importance Plot", use_column_width=True)
    st.write("*(Replace with your actual feature importance plot)*")


# --- Main Application Logic ---

def main():
    st.sidebar.title("Navigation Menu")
    st.sidebar.markdown("---") # Add a horizontal line for separation

    # Create a radio button menu in the sidebar
    # You can also use st.selectbox, st.tabs, or custom buttons
    menu_selection = st.sidebar.radio(
        "Go to",
        ("Home", "Data Exploration", "Model Insights")
    )

    # --- Display Page Content Based on Selection ---
    if menu_selection == "Home":
        home_page()
    elif menu_selection == "Data Exploration":
        data_exploration_page()
    elif menu_selection == "Model Insights":
        model_insights_page()

    st.sidebar.markdown("---")
    st.sidebar.info("Built with Streamlit")

if __name__ == "__main__":
     main()
     
# <code style="background:MediumSlateBlue;color:white">1. Implementation </code>
# <code style="background:MediumSlateBlue;color:white">1. Implementation </code>
# <code style="background:MediumSlateBlue;color:white">1. Implementation </code>