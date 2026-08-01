import os
import csv
import json
import urllib.request
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

DATASET_URL = "https://raw.githubusercontent.com/sarankumar1325/COGNIFYZ-DATA-SCIENCE-INTERNSHIP-/main/Dataset.csv"
LOCAL_DATA_PATH = "Dataset.csv"
RESULTS_DIR = "results"

def ensure_dataset():
    if not os.path.exists(LOCAL_DATA_PATH):
        print(f"[{LOCAL_DATA_PATH}] not found locally. Downloading standard restaurant dataset...")
        try:
            req = urllib.request.Request(DATASET_URL, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response, open(LOCAL_DATA_PATH, 'wb') as out_file:
                out_file.write(response.read())
            print("Download complete!")
        except Exception as e:
            print(f"Error downloading dataset: {e}")
            raise

def run_analysis():
    ensure_dataset()
    os.makedirs(RESULTS_DIR, exist_ok=True)

    print(f"Loading {LOCAL_DATA_PATH}...")
    try:
        df = pd.read_csv(LOCAL_DATA_PATH, encoding='ISO-8859-1')
    except Exception as e:
        df = pd.read_csv(LOCAL_DATA_PATH, encoding='utf-8', errors='ignore')

    # Clean column names (strip leading BOM or spaces if any)
    df.columns = [col.strip().lstrip('\ufeff') for col in df.columns]

    print(f"Dataset loaded successfully with shape: {df.shape}")

    # 1. Identify and clean the Cuisines column
    if 'Cuisines' not in df.columns:
        raise ValueError("Column 'Cuisines' not found in dataset!")

    total_restaurants = len(df)
    
    # Drop rows where Cuisines is missing/NaN/empty
    valid_df = df.dropna(subset=['Cuisines']).copy()
    valid_df['Cuisines_clean'] = valid_df['Cuisines'].astype(str).str.strip()
    valid_df = valid_df[valid_df['Cuisines_clean'] != '']
    
    total_valid_restaurants = len(valid_df)
    print(f"Total evaluated restaurants: {total_restaurants} | Valid cuisine entries: {total_valid_restaurants}")

    # 2. Extract and count individual cuisines (handling comma-delimited strings)
    cuisine_counts = {}
    for cuisines_str in valid_df['Cuisines_clean']:
        # Split by comma and clean individual cuisine names
        individual_cuisines = [c.strip() for c in cuisines_str.split(',') if c.strip()]
        for c in individual_cuisines:
            cuisine_counts[c] = cuisine_counts.get(c, 0) + 1

    # Sort cuisines by frequency descending
    sorted_cuisines = sorted(cuisine_counts.items(), key=lambda x: x[1], reverse=True)
    
    # 3. Determine top 3 cuisines and calculate exact percentages
    top_3_list = []
    for rank, (cuisine_name, count) in enumerate(sorted_cuisines[:3], start=1):
        pct_valid = round((count / total_valid_restaurants) * 100, 4) if total_valid_restaurants > 0 else 0
        pct_total = round((count / total_restaurants) * 100, 4) if total_restaurants > 0 else 0
        top_3_list.append({
            "rank": rank,
            "cuisine": cuisine_name,
            "count": count,
            "percentage_of_valid_restaurants": pct_valid,
            "percentage_of_total_restaurants": pct_total
        })

    # Prepare complete dictionary of counts for UI usage
    top_25_list = [{"cuisine": c, "count": cnt, "percentage": round((cnt/total_valid_restaurants)*100, 2)} 
                   for c, cnt in sorted_cuisines[:25]]

    results_data = {
        "dataset_metadata": {
            "total_restaurants_in_dataset": total_restaurants,
            "restaurants_with_valid_cuisines": total_valid_restaurants,
            "unique_cuisines_discovered": len(cuisine_counts)
        },
        "top_3_cuisines": top_3_list,
        "top_25_distribution": top_25_list
    }

    # Save to JSON
    json_path = os.path.join(RESULTS_DIR, "top_cuisines.json")
    with open(json_path, 'w', encoding='utf-8') as fp:
        json.dump(results_data, fp, indent=4)
    print(f"Saved analytics summary to {json_path}")

    # 4. Save visualization chart
    chart_df = pd.DataFrame(top_25_list[:10])
    
    # Assign distinct colors to highlight the Top 3 vs others
    colors = ['#FF4B4B', '#FF8040', '#FFAE34'] + ['#4E5D6C'] * (len(chart_df) - 3)
    
    fig = go.Figure(data=[
        go.Bar(
            x=chart_df['cuisine'],
            y=chart_df['count'],
            marker_color=colors,
            text=chart_df['percentage'].apply(lambda p: f"{p}%"),
            textposition='outside',
            hovertemplate="<b>%{x}</b><br>Count: %{y}<br>Percentage: %{text}<extra></extra>"
        )
    ])

    fig.update_layout(
        title="<b>Top 10 Most Common Cuisines</b> (Top 3 Highlighted in Vibrant Orange/Red)",
        xaxis_title="<b>Cuisine Category</b>",
        yaxis_title="<b>Number of Restaurants Serving</b>",
        template="plotly_white",
        font=dict(family="Inter, Roboto, Arial", size=13, color="#2C3E50"),
        plot_bgcolor="#F8F9FA",
        paper_bgcolor="white",
        margin=dict(l=60, r=40, t=80, b=60),
        height=600,
        width=1000
    )

    png_path = os.path.join(RESULTS_DIR, "top_cuisines_chart.png")
    html_path = os.path.join(RESULTS_DIR, "top_cuisines_chart.html")
    
    # Save interactive HTML
    fig.write_html(html_path)
    print(f"Saved interactive chart to {html_path}")

    # Save static PNG using Kaleido (with fallback)
    try:
        fig.write_image(png_path, scale=2)
        print(f"Saved high-res PNG chart to {png_path}")
    except Exception as e:
        print(f"Kaleido PNG rendering encountered issue ({e}). Applying matplotlib fallback for static image...")
        import matplotlib.pyplot as plt
        plt.figure(figsize=(11, 6), dpi=150)
        bars = plt.bar(chart_df['cuisine'], chart_df['count'], color=['#FF4B4B', '#FF8040', '#FFAE34'] + ['#4E5D6C'] * (len(chart_df)-3))
        plt.title('Top 10 Most Common Cuisines (Top 3 Highlighted)', fontsize=15, fontweight='bold', pad=15)
        plt.xlabel('Cuisine Category', fontsize=12, fontweight='bold')
        plt.ylabel('Number of Restaurants Serving', fontsize=12, fontweight='bold')
        plt.xticks(rotation=30, ha='right')
        plt.grid(axis='y', linestyle='--', alpha=0.5)
        for idx, bar in enumerate(bars):
            height = bar.get_height()
            pct_text = f"{chart_df['percentage'].iloc[idx]}%"
            plt.text(bar.get_x() + bar.get_width()/2., height + 40, pct_text, ha='center', va='bottom', fontsize=10, fontweight='bold')
        plt.tight_layout()
        plt.savefig(png_path)
        plt.close()
        print(f"Saved high-res static chart via fallback to {png_path}")

    print("\n--- ANALYSIS SUMMARY ---")
    for item in top_3_list:
        print(f"Rank {item['rank']}: {item['cuisine']} -> {item['count']} restaurants ({item['percentage_of_valid_restaurants']}%)")
    print("------------------------\n")

if __name__ == "__main__":
    run_analysis()
