import os
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import analysis

# Configure Streamlit Page Settings
st.set_page_config(
    page_title="Top Cuisines Analytics | Restaurant Intelligence",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject High-End Custom CSS for Vibrant Aesthetics
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Inter:wght@400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    h1, h2, h3 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700 !important;
    }
    
    /* Vibrant Gradient Banner Title */
    .title-container {
        background: linear-gradient(135deg, #1E1E2F 0%, #292942 50%, #3D2C5E 100%);
        padding: 2.5rem 3rem;
        border-radius: 16px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
        color: white;
        margin-bottom: 2rem;
        border-left: 6px solid #FF4B4B;
    }
    
    .title-main {
        font-size: 2.4rem;
        margin-bottom: 0.5rem;
        background: linear-gradient(90deg, #FFFFFF, #FFB9B9, #FF7676);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .title-sub {
        font-size: 1.1rem;
        color: #D6D6F5;
        font-weight: 300;
        margin-top: 0;
    }

    /* Premium Metric KPI Cards */
    .metric-card-box {
        background: linear-gradient(145deg, #242736, #1A1C27);
        padding: 1.5rem;
        border-radius: 14px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.12);
        border: 1px solid rgba(255, 255, 255, 0.08);
        text-align: center;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 14px 32px rgba(255, 75, 75, 0.25);
        border-color: rgba(255, 75, 75, 0.4);
    }

    .metric-badge-1 { background-color: #FF4B4B; color: white; padding: 4px 12px; border-radius: 20px; font-size: 0.85rem; font-weight: bold; display: inline-block; margin-bottom: 10px; }
    .metric-badge-2 { background-color: #FF8040; color: white; padding: 4px 12px; border-radius: 20px; font-size: 0.85rem; font-weight: bold; display: inline-block; margin-bottom: 10px; }
    .metric-badge-3 { background-color: #FFAE34; color: #1E1E2F; padding: 4px 12px; border-radius: 20px; font-size: 0.85rem; font-weight: bold; display: inline-block; margin-bottom: 10px; }

    .metric-title {
        font-family: 'Outfit', sans-serif;
        font-size: 1.7rem;
        font-weight: 700;
        color: #FFFFFF;
        margin: 8px 0;
    }
    
    .metric-stat {
        font-size: 2.2rem;
        font-weight: 800;
        color: #FF7373;
        margin: 0;
    }
    
    .metric-desc {
        font-size: 1.05rem;
        color: #A0A5B8;
        margin-top: 5px;
    }
    
    /* Highlight containers */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 48px;
        border-radius: 8px 8px 0px 0px;
        font-size: 1rem;
        font-weight: 600;
        padding: 0 24px;
        background-color: rgba(255, 255, 255, 0.03);
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(255, 75, 75, 0.15) !important;
        color: #FF4B4B !important;
        border-bottom: 2px solid #FF4B4B !important;
    }
    
    /* Sidebar aesthetic adjustments */
    section[data-testid="stSidebar"] {
        background-color: #14161F;
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    </style>
""", unsafe_allow_html=True)

# Helper: Load dataset dynamically or fetch default
@st.cache_data(show_spinner="⏳ Processing restaurant dataset & calculating culinary distributions...")
def get_dataset_and_analytics(file_obj=None):
    if file_obj is not None:
        try:
            df = pd.read_csv(file_obj, encoding='ISO-8859-1')
        except Exception:
            df = pd.read_csv(file_obj, encoding='utf-8', errors='ignore')
    else:
        analysis.ensure_dataset()
        try:
            df = pd.read_csv("Dataset.csv", encoding='ISO-8859-1')
        except Exception:
            df = pd.read_csv("Dataset.csv", encoding='utf-8', errors='ignore')
            
    df.columns = [col.strip().lstrip('\ufeff') for col in df.columns]
    
    # Clean Cuisines column
    if 'Cuisines' in df.columns:
        valid_df = df.dropna(subset=['Cuisines']).copy()
        valid_df['Cuisines_clean'] = valid_df['Cuisines'].astype(str).str.strip()
        valid_df = valid_df[valid_df['Cuisines_clean'] != '']
    else:
        valid_df = df.copy()
        valid_df['Cuisines_clean'] = ""

    # Compute Cuisine Frequency Distribution
    cuisine_counts = {}
    for c_str in valid_df['Cuisines_clean']:
        for piece in c_str.split(','):
            c_name = piece.strip()
            if c_name:
                cuisine_counts[c_name] = cuisine_counts.get(c_name, 0) + 1
                
    total_valid = len(valid_df)
    sorted_items = sorted(cuisine_counts.items(), key=lambda x: x[1], reverse=True)
    
    cuisine_df = pd.DataFrame([
        {
            "Rank": i+1,
            "Cuisine": c,
            "Restaurant Count": cnt,
            "Serving Percentage": round((cnt / total_valid) * 100, 2) if total_valid > 0 else 0
        }
        for i, (c, cnt) in enumerate(sorted_items)
    ])
    
    return df, valid_df, cuisine_df

# --- HEADER SECTION ---
st.markdown("""
    <div class="title-container">
        <div class="title-main">🍽️ Top Cuisines Analytics & Restaurant Intelligence</div>
        <div class="title-sub">Interactive Data Science Executive Dashboard • Culinary Distribution & Market Penetration Analysis</div>
    </div>
""", unsafe_allow_html=True)

# --- SIDEBAR & INTERACTION ENGINE ---
with st.sidebar:
    st.markdown("## ⚙️ **Data Exploration Engine**")
    st.markdown("Customize filters or upload custom datasets for live exploratory analysis.")
    
    uploaded_file = st.file_uploader("📂 Upload Custom Dataset.csv", type=["csv"], help="Drop any Kaggle/Zomato restaurant format CSV here to instantly analyze.")
    
    st.markdown("---")
    st.markdown("### 🔍 **Dynamic Filtering Suite**")
    
    # Load raw dataframe
    raw_df, valid_df, full_cuisine_df = get_dataset_and_analytics(uploaded_file)
    
    # Filter by City
    available_cities = sorted(raw_df['City'].dropna().unique()) if 'City' in raw_df.columns else []
    selected_cities = st.multiselect("📍 Filter by City:", available_cities, default=[], help="Leave empty to include all worldwide cities.")
    
    # Filter by Price Range
    if 'Price range' in raw_df.columns:
        min_p, max_p = int(raw_df['Price range'].min()), int(raw_df['Price range'].max())
        selected_price = st.slider("💵 Price Range ($ to $$$$):", min_value=min_p, max_value=max_p, value=(min_p, max_p))
    else:
        selected_price = (1, 4)
        
    # Filter by Aggregate Rating
    if 'Aggregate rating' in raw_df.columns:
        min_r, max_r = float(raw_df['Aggregate rating'].min()), float(raw_df['Aggregate rating'].max())
        min_rating = st.slider("⭐ Minimum Aggregate Rating:", min_value=0.0, max_value=max_r, value=0.0, step=0.1)
    else:
        min_rating = 0.0

    st.markdown("---")
    st.markdown("### 🏆 **Visual Settings**")
    top_n = st.slider("📊 Top N Cuisines to Display in Charts:", min_value=3, max_value=30, value=10, step=1)
    
    st.markdown("---")
    st.caption("⚡ Powered by Google Antigravity & Streamlit Enterprise UI • Production Container Ready")

# --- APPLY FILTERS TO DATASET ---
filtered_df = valid_df.copy()
if selected_cities:
    filtered_df = filtered_df[filtered_df['City'].isin(selected_cities)]
if 'Price range' in filtered_df.columns:
    filtered_df = filtered_df[(filtered_df['Price range'] >= selected_price[0]) & (filtered_df['Price range'] <= selected_price[1])]
if 'Aggregate rating' in filtered_df.columns:
    filtered_df = filtered_df[filtered_df['Aggregate rating'] >= min_rating]

# Re-compute cuisine stats on filtered subset
filtered_counts = {}
for c_str in filtered_df['Cuisines_clean']:
    for piece in c_str.split(','):
        c_name = piece.strip()
        if c_name:
            filtered_counts[c_name] = filtered_counts.get(c_name, 0) + 1

total_filtered = len(filtered_df)
sorted_filtered = sorted(filtered_counts.items(), key=lambda x: x[1], reverse=True)
active_cuisine_df = pd.DataFrame([
    {
        "Rank": i+1,
        "Cuisine": c,
        "Restaurant Count": cnt,
        "Serving Percentage": round((cnt / total_filtered) * 100, 2) if total_filtered > 0 else 0
    }
    for i, (c, cnt) in enumerate(sorted_filtered)
])

# --- TABS LAYOUT ---
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Executive Dashboard", 
    "🔍 Interactive Data Explorer", 
    "📈 Culinary & Rating Insights", 
    "📋 Export & Deployment Specs"
])

# === TAB 1: EXECUTIVE DASHBOARD ===
with tab1:
    st.markdown(f"### 🏆 **Top 3 Dominant Cuisines** (Evaluated across **{total_filtered:,}** matching restaurants)")
    
    top_3 = active_cuisine_df.head(3).to_dict('records')
    while len(top_3) < 3:
        top_3.append({"Rank": "-", "Cuisine": "N/A", "Restaurant Count": 0, "Serving Percentage": 0.0})
        
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.markdown(f"""
            <div class="metric-card-box">
                <span class="metric-badge-1">🥇 RANK 1 • GOLD</span>
                <div class="metric-title">{top_3[0]['Cuisine']}</div>
                <div class="metric-stat">{top_3[0]['Serving Percentage']}%</div>
                <div class="metric-desc">Served at <b>{top_3[0]['Restaurant Count']:,}</b> restaurants</div>
            </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
            <div class="metric-card-box">
                <span class="metric-badge-2">🥈 RANK 2 • SILVER</span>
                <div class="metric-title">{top_3[1]['Cuisine']}</div>
                <div class="metric-stat">{top_3[1]['Serving Percentage']}%</div>
                <div class="metric-desc">Served at <b>{top_3[1]['Restaurant Count']:,}</b> restaurants</div>
            </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
            <div class="metric-card-box">
                <span class="metric-badge-3">🥉 RANK 3 • BRONZE</span>
                <div class="metric-title">{top_3[2]['Cuisine']}</div>
                <div class="metric-stat">{top_3[2]['Serving Percentage']}%</div>
                <div class="metric-desc">Served at <b>{top_3[2]['Restaurant Count']:,}</b> restaurants</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Interactive Plotly Charts Section
    col_bar, col_pie = st.columns([1.6, 1])
    
    with col_bar:
        st.markdown(f"#### 📉 **Top {top_n} Cuisine Frequency Distribution**")
        chart_df = active_cuisine_df.head(top_n).copy()
        
        # Color coding: top 3 highlight
        bar_colors = ['#FF4B4B', '#FF8040', '#FFAE34'] + ['#627282'] * (len(chart_df) - 3)
        
        fig_bar = go.Figure(data=[
            go.Bar(
                x=chart_df['Cuisine'],
                y=chart_df['Restaurant Count'],
                marker_color=bar_colors,
                text=chart_df['Serving Percentage'].apply(lambda p: f"{p}%"),
                textposition='outside',
                hovertemplate="<b>%{x}</b><br>Restaurants: %{y}<br>Market Share: %{text}<extra></extra>"
            )
        ])
        fig_bar.update_layout(
            template="plotly_dark",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            xaxis_title="Cuisine Category",
            yaxis_title="Restaurant Frequency",
            font=dict(family="Inter", size=13),
            margin=dict(l=40, r=20, t=30, b=40),
            height=430
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_pie:
        st.markdown("#### 🥧 **Market Share Donut (Top Cuisines)**")
        fig_pie = px.pie(
            chart_df, 
            names='Cuisine', 
            values='Restaurant Count',
            hole=0.48,
            color_discrete_sequence=['#FF4B4B', '#FF8040', '#FFAE34', '#00C897', '#0081C9', '#85586F', '#DF2E38', '#5E63B6']
        )
        fig_pie.update_layout(
            template="plotly_dark",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter", size=13),
            margin=dict(l=20, r=20, t=30, b=30),
            height=430,
            showlegend=True
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)

# === TAB 2: INTERACTIVE DATA EXPLORER ===
with tab2:
    st.markdown("### 🔍 **Filter & Explore Raw Restaurant Datasets**")
    st.markdown("Analyze specific subset slices of restaurants matching your sidebar criteria.")
    
    col_stat1, col_stat2, col_stat3 = st.columns(3)
    with col_stat1:
        st.metric("Total Active Restaurants in Slice", f"{len(filtered_df):,}")
    with col_stat2:
        st.metric("Distinct Cuisines Found", f"{len(active_cuisine_df):,}")
    with col_stat3:
        avg_cost = f"{filtered_df['Average Cost for two'].mean():.1f}" if 'Average Cost for two' in filtered_df.columns and len(filtered_df)>0 else "N/A"
        st.metric("Average Cost for Two (Overall)", f"₹{avg_cost}" if avg_cost != "N/A" else "N/A")
        
    st.markdown("#### 📋 **Filtered Datagrid Viewer**")
    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=450
    )
    
    csv_data = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Slice as CSV",
        data=csv_data,
        file_name="filtered_restaurant_data.csv",
        mime="text/csv",
        help="Export the current filtered table to your local machine."
    )

# === TAB 3: CULINARY & RATING INSIGHTS ===
with tab3:
    st.markdown("### 📈 **Deep Culinary Insights & Rating Correlations**")
    st.markdown("Evaluate how top culinary offerings perform in consumer aggregate ratings and price point positioning.")
    
    if 'Aggregate rating' in filtered_df.columns and 'Price range' in filtered_df.columns and len(filtered_df) > 0:
        # Create unrolled dataframe for box plot analysis of top 10 cuisines
        top_10_names = active_cuisine_df.head(10)['Cuisine'].tolist()
        
        rows = []
        for idx, r in filtered_df.iterrows():
            c_str = str(r['Cuisines_clean'])
            for piece in c_str.split(','):
                c_name = piece.strip()
                if c_name in top_10_names:
                    rows.append({
                        "Cuisine": c_name,
                        "Aggregate Rating": float(r['Aggregate rating']) if pd.notnull(r['Aggregate rating']) else 0.0,
                        "Price Range": int(r['Price range']) if pd.notnull(r['Price range']) else 1,
                        "Votes": int(r['Votes']) if 'Votes' in r and pd.notnull(r['Votes']) else 0
                    })
                    
        if rows:
            unrolled_df = pd.DataFrame(rows)
            
            c_box1, c_box2 = st.columns(2)
            with c_box1:
                st.markdown("#### ⭐ **Rating Distributions per Top Cuisine (Box Plot)**")
                fig_box = px.box(
                    unrolled_df[unrolled_df['Aggregate Rating'] > 0], 
                    x="Cuisine", 
                    y="Aggregate Rating",
                    color="Cuisine",
                    color_discrete_sequence=['#FF4B4B', '#FF8040', '#FFAE34', '#00C897', '#0081C9', '#85586F']
                )
                fig_box.update_layout(template="plotly_dark", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", showlegend=False)
                st.plotly_chart(fig_box, use_container_width=True)

            with c_box2:
                st.markdown("#### 💬 **Total Customer Votes Aggregated by Cuisine**")
                votes_df = unrolled_df.groupby("Cuisine")["Votes"].sum().reset_index().sort_values(by="Votes", ascending=False)
                fig_votes = px.bar(
                    votes_df,
                    x="Cuisine",
                    y="Votes",
                    color="Votes",
                    color_continuous_scale="Reds"
                )
                fig_votes.update_layout(template="plotly_dark", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
                st.plotly_chart(fig_votes, use_container_width=True)
    else:
        st.info("Additional numerical rating and vote features are required in the dataset to generate deep correlation plots.")

# === TAB 4: EXPORT & DEPLOYMENT SPECS ===
with tab4:
    st.markdown("### 📋 **Generated Analytics Reports & Deployment Status**")
    st.markdown("Review automated JSON analytics output and system deployment specifications.")
    
    col_rep1, col_rep2 = st.columns([1.2, 1])
    
    with col_rep1:
        st.markdown("#### 📦 **Task 1 Summary Analytics Output (JSON)**")
        json_path = os.path.join("results", "top_cuisines.json")
        if os.path.exists(json_path):
            with open(json_path, "r", encoding="utf-8") as fp:
                saved_json = json.load(fp)
            st.json(saved_json)
            st.download_button(
                label="📥 Download Summary results (top_cuisines.json)",
                data=json.dumps(saved_json, indent=4),
                file_name="top_cuisines.json",
                mime="application/json"
            )
        else:
            st.warning("⚠️ analytical summary JSON file not yet generated. Run `python analysis.py` or refresh.")
            
    with col_rep2:
        st.markdown("#### 🚀 **System Container Deployment Configuration**")
        st.code("""# Docker Command Cheat Sheet:
# 1. Build production container image:
docker build -t top-cuisines-app .

# 2. Run container locally on Port 8501:
docker run -p 8501:8501 --rm top-cuisines-app

# 3. Access Live Web Endpoint:
http://localhost:8501
""", language="bash")
        
        st.success("✅ **Live Status:** Application containerized and ready for GCP Cloud Run, Heroku, or Render hosting.")

st.markdown("---")
st.caption("© 2026 Google Antigravity • Advanced Agentic AI Data Solutions & Analytics Engineering")
