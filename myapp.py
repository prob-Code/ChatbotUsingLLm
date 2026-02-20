import streamlit as st
import numpy as np
import pandas as pd

# --- Page Config ---
st.set_page_config(page_title="My First App", page_icon="🚀", layout="wide")

# --- Sidebar ---
st.sidebar.title("🧭 Navigation")
st.sidebar.image("https://picsum.photos/400/300", caption="Random Image", use_container_width=True)
section = st.sidebar.radio("Go to", ["🏠 Home", "📊 Charts", "🎬 Media", "📂 Upload", "🧪 Widgets"])

# --- Header ---
st.title("🚀 Hello, Streamlit!")
st.write("This is my first Streamlit app")
st.markdown("---")

# --- Home Section ---
if section == "🏠 Home":
    st.header("👋 Welcome")
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Enter your name", key="home_name")
    with col2:
        st.write("")  # spacer
        st.write("")
        if st.button("Submit", key="home_submit"):
            if name:
                st.success(f"Hello, {name}! 🎉")
            else:
                st.warning("Please enter your name first.")

# --- Charts Section ---
elif section == "📊 Charts":
    st.header("📊 Data Visualization")
    df = pd.DataFrame(np.random.randn(10, 3), columns=["A", "B", "C"])

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Line Chart")
        st.line_chart(df)
    with col2:
        st.subheader("Bar Chart")
        st.bar_chart(df)

    st.subheader("Raw Data")
    st.dataframe(df, use_container_width=True)

# --- Media Section ---
elif section == "🎬 Media":
    st.header("🎬 Media Player")
    st.video("https://www.youtube.com/watch?v=Tp0psEXUPOc")

# --- Upload Section ---
elif section == "📂 Upload":
    st.header("📂 Upload CSV")
    upload_file = st.file_uploader("Upload your CSV file here", type="csv")
    if upload_file is not None:
        df = pd.read_csv(upload_file)
        st.dataframe(df, use_container_width=True)

# --- Widgets Demo Section ---
elif section == "🧪 Widgets":
    st.header("🧪 Widget Showcase")

    st.subheader("Text Inputs")
    st.text_input("Enter your name", key="widget_name")
    st.text_area("Enter your text", key="widget_textarea")

    st.subheader("Numeric Inputs")
    st.number_input("Enter a number", key="widget_number")
    st.slider("Select a value", 0, 10, key="widget_slider")

    st.subheader("Selection Widgets")
    st.selectbox("Select an option", ["Option 1", "Option 2", "Option 3"], key="widget_select")
    st.multiselect("Select multiple options", ["Option 1", "Option 2", "Option 3"], key="widget_multi")
    st.radio("Select an option", ["Option 1", "Option 2", "Option 3"], key="widget_radio")

    st.subheader("Actions")
    st.button("Click me", key="widget_btn")
    st.checkbox("Check me", key="widget_check")

    st.subheader("Code Display")
    st.code('print("Hello, World!")')

# --- Footer ---
st.markdown("---")
st.caption("Built with ❤️ using Streamlit")