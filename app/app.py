import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Mental Health & Social Media Balance", layout="wide")

@st.cache_data
def load_data(path="Mental_Health_and_Social_Media_Balance_Dataset.csv"):
    return pd.read_csv(path)

st.title("🧠 Mental Health & Social Media Balance Dashboard")

try:
    df = load_data()
except FileNotFoundError:
    st.error("Dataset not found. Please place 'Mental_Health_and_Social_Media_Balance_Dataset.csv' in the same folder as this app.")
    st.stop()

st.subheader("Dataset preview")
st.dataframe(df.head())

# Ensure friendly column names (optional rename if columns present)
rename_map = {
    "Daily_Screen_Time(hrs)": "Screen_Time",
    "Sleep_Quality(1-10)": "Sleep_Quality",
    "Stress_Level(1-10)": "Stress_Level",
    "Days_Without_Social_Media": "Days_Offline",
    "Exercise_Frequency(week)": "Exercise_Freq",
    "Happiness_Index(1-10)": "Happiness"
}
df = df.rename(columns={k:v for k,v in rename_map.items() if k in df.columns})

num_cols = df.select_dtypes(include='number').columns.tolist()

st.sidebar.header("Choose a Graph Type")
plot_type = st.sidebar.selectbox("Select", ["Univariate", "Bivariate", "Correlation Heatmap", "Platform Comparison"])

if plot_type == "Univariate":
    if not num_cols:
        st.warning("No numeric columns found.")
    else:
        col = st.sidebar.selectbox("Choose Column", num_cols)
        bins = st.sidebar.slider("Bins", 5, 50, 20)
        fig, ax = plt.subplots()
        sns.histplot(df[col].dropna(), kde=True, bins=bins, ax=ax)
        ax.set_title(f"Distribution of {col}")
        st.pyplot(fig)
        st.markdown(f"**Insight:** Describe the distribution of **{col}** here.")

elif plot_type == "Bivariate":
    if len(num_cols) < 2:
        st.warning("Not enough numeric columns for bivariate plot.")
    else:
        x = st.sidebar.selectbox("X-axis", num_cols, index=0)
        y = st.sidebar.selectbox("Y-axis", num_cols, index=1)
        hue_options = [None] + df.select_dtypes(include='object').columns.tolist()
        hue = st.sidebar.selectbox("Color by (optional)", hue_options)
        fig, ax = plt.subplots()
        if hue and hue in df.columns:
            sns.scatterplot(data=df, x=x, y=y, hue=hue, ax=ax, palette='deep')
        else:
            sns.scatterplot(data=df, x=x, y=y, ax=ax)
        ax.set_title(f"{x} vs {y}")
        st.pyplot(fig)
        st.markdown(f"**Insight:** Explain relationship between **{x}** and **{y}**.")

elif plot_type == "Correlation Heatmap":
    if not num_cols:
        st.warning("No numeric columns to compute correlation.")
    else:
        st.subheader("Correlation heatmap for numeric features")
        corr = df[num_cols].corr()
        fig, ax = plt.subplots(figsize=(8,6))
        sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)
        st.markdown("**Insight:** Point out strong correlations (positive/negative).")

else:  # Platform Comparison
    cat_cols = df.select_dtypes(include='object').columns.tolist()
    platform_col = None
    for candidate in ['Social_Media_Platform', 'Platform', 'social_media_platform', 'platform']:
        if candidate in df.columns:
            platform_col = candidate
            break
    target_col = None
    for candidate in ['Happiness', 'Happiness_Index(1-10)', 'Stress_Level(1-10)', 'Stress_Level', 'Happiness_Index']:
        if candidate in df.columns:
            target_col = candidate
            break
    if platform_col is None or target_col is None:
        st.warning('Platform or target column not found for platform comparison.')
    else:
        st.subheader(f"Average {target_col} by {platform_col}")
        fig, ax = plt.subplots(figsize=(8,4))
        order = df[platform_col].value_counts().index
        sns.barplot(data=df, x=platform_col, y=target_col, estimator=pd.Series.mean, ci=None, order=order, ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45)
        st.pyplot(fig)
        st.markdown(f"**Insight:** Which platforms show higher/lower **{target_col}**?")
