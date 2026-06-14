import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Page Configuration (Sets up a clean layout)
st.set_page_config(page_title="Titanic Survival Insights", layout="wide", initial_sidebar_state="expanded")

# 2. Force Global Premium Dark Theme for Matplotlib/Seaborn
plt.rcParams.update({
    'figure.facecolor': '#121212',  
    'axes.facecolor': '#1c1c1c',    
    'text.color': '#ffffff',        
    'axes.labelcolor': '#ffffff',   
    'xtick.color': '#cccccc',       
    'ytick.color': '#cccccc',       
    'grid.color': '#333333'         
})

# 3. Load and Clean Data (Using your path fix if necessary)
@st.cache_data  # Keeps the app fast by loading data only once
def load_data():
    # Update this path if your file is in your Downloads folder
    data = pd.read_csv(r'C:\Users\PROBOOK\Desktop\my datasets\Titanic-Dataset.csv')
    data['Age'] = data['Age'].fillna(data['Age'].median())
    data['Embarked'] = data['Embarked'].fillna(data['Embarked'].mode()[0])
    return data

df = load_data()

# 4. Header Section
st.title("🚢 TITANIC EXPLORATORY DATA ANALYSIS  DASHBOARD")
st.markdown("An interactive portfolio project exploring the socio-demographic factors influencing survival rates.")
st.markdown("---")

# 5. Interactive Sidebar Filters
st.sidebar.header("Filter Options")

gender_filter = st.sidebar.multiselect(
    "Select Gender:",
    options=df['Sex'].unique(),
    default=df['Sex'].unique()
)

class_filter = st.sidebar.multiselect(
    "Select Passenger Class:",
    options=sorted(df['Pclass'].unique()),
    default=sorted(df['Pclass'].unique())
)

# Apply filters to the dataset dynamically
filtered_df = df[(df['Sex'].isin(gender_filter)) & (df['Pclass'].isin(class_filter))]

# 6. Top Level KPIs / Metrics
metric1, metric2, metric3 = st.columns(3)

with metric1:
    st.metric(label="Total Passengers Displayed", value=len(filtered_df))
with metric2:
    if len(filtered_df) > 0:
        survival_rate = (filtered_df['Survived'].sum() / len(filtered_df)) * 100
        st.metric(label="Average Survival Rate", value=f"{survival_rate:.1f}%")
    else:
        st.metric(label="Average Survival Rate", value="0.0%")
with metric3:
    st.metric(label="Max Ticket Fare Paid", value=f"${filtered_df['Fare'].max() if len(filtered_df) > 0 else 0:.2f}")

st.markdown("---")

# 7. Visualizations Section
if len(filtered_df) > 0:
    chart1, chart2 = st.columns(2)

    with chart1:
        st.subheader("Age Distribution vs. Survival Density")
        fig, ax = plt.subplots(figsize=(8, 5))
        
        # Check if we have both classes present in filtered data to prevent plotting errors
        if len(filtered_df[filtered_df['Survived'] == 1]) > 0:
            sns.kdeplot(data=filtered_df[filtered_df['Survived'] == 1]['Age'], label='Survived', fill=True, color='#00adb5', ax=ax)
        if len(filtered_df[filtered_df['Survived'] == 0]) > 0:
            sns.kdeplot(data=filtered_df[filtered_df['Survived'] == 0]['Age'], label='Died', fill=True, color='#ff5722', ax=ax)
        
        ax.set_xlabel("Age")
        ax.set_ylabel("Density")
        ax.legend()
        st.pyplot(fig)

    with chart2:
        st.subheader("Survival Rate by Passenger Class")
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.barplot(x='Pclass', y='Survived', data=filtered_df, palette='muted', errorbar=None, ax=ax)
        ax.set_ylabel("Proportion Survived")
        ax.set_xlabel("Passenger Class")
        st.pyplot(fig)
else:
    st.warning("No data available for the selected filters. Please adjust your sidebar choices.")