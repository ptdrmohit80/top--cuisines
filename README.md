# 🍽️ Top Cuisines Analytics & Interactive Restaurant Intelligence

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.60+-FF4B4B.svg?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Visualizations-3F4F75.svg?style=for-the-badge&logo=plotly&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg?style=for-the-badge&logo=docker&logoColor=white)

An end-to-end interactive **Data Analytics Engine** and **Streamlit Web Dashboard** designed for restaurant culinary exploration, automated distribution modeling, and containerized deployment. Engineered specifically for **Task 1 (Top Cuisines Analysis)**.

---

## 🏆 Executive Summary (Top 3 Dominant Cuisines)

Out of **9,551 evaluated restaurants**, our analytics engine identified **145 unique cuisine categories** across worldwide dining spots.

| Rank | Cuisine Category | Total Restaurants Serving | Market Share (% of Valid Restaurants) |
| :---: | :--- | :---: | :---: |
| 🥇 **Rank 1** | **North Indian** | **3,960** | **41.50%** |
| 🥈 **Rank 2** | **Chinese** | **2,735** | **28.66%** |
| 🥉 **Rank 3** | **Fast Food** | **1,986** | **20.81%** |

> *Note: Percentages represent the proportion of restaurants serving each respective cuisine out of 9,542 validated culinary records.*

---

## ✨ Key Features & Highlights

1. **Automated Analytics Engine (`analysis.py`)**:
   - Automatically detects or downloads the standard Zomato/Cognifyz dataset (`Dataset.csv`).
   - Handles missing values, cleans UTF-8 anomalies, and parses multi-cuisine comma-delimited strings (`"North Indian, Chinese, Fast Food"`).
   - Automatically generates structured JSON metrics (`results/top_cuisines.json`) and high-resolution visualization graphics (`results/top_cuisines_chart.png`).

2. **Interactive Streamlit Web Dashboard (`app.py`)**:
   - **Modern UI Architecture:** Built with custom CSS glassmorphism styling and tailored Google Fonts (*Outfit* & *Inter*).
   - **Executive Dashboard:** Displays prominent KPI medal cards (Gold, Silver, Bronze) with dynamic reactive counts.
   - **Interactive Plotly Visualizations:** Includes configurable Top-$N$ bar chart distribution and donut market share graphs.
   - **Live Exploration & Filtering Suite:** Filter restaurants by City, Price Range ($ to $$$$), and Minimum Customer Aggregate Rating.
   - **Custom CSV Upload:** Support for drag-and-drop custom dataset analysis and filtered CSV downloads.

3. **Cloud & Container Ready**:
   - Fully dockerized with a production-ready `Dockerfile` and optimized `.dockerignore`.
   - Lightweight dependencies (`pandas`, `plotly`, `streamlit`, `kaleido`) configured in `requirements.txt`.

---

## 🚀 Quick Start & Installation

### Option 1: Local Python Virtual Environment

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/top-cuisines-analysis.git
   cd top-cuisines-analysis
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install minimal packages:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Data Analytics Pipeline:**
   ```bash
   python analysis.py
   ```
   *This generates `results/top_cuisines.json` and static visual charts.*

5. **Launch Interactive Web App:**
   ```bash
   streamlit run app.py
   ```
   *Access your live dashboard immediately at `http://localhost:8501`.*

---

### Option 2: Docker Containerization

1. **Build the Docker image:**
   ```bash
   docker build -t top-cuisines-app .
   ```

2. **Run containerized web server:**
   ```bash
   docker run -p 8501:8501 --rm top-cuisines-app
   ```
   *Navigate to `http://localhost:8501` in your browser.*

---

## 📂 Project Directory Structure

```
├── Dataset.csv                 # Standard restaurant dataset (auto-download fallback included)
├── requirements.txt            # Python dependency specifications
├── Dockerfile                  # Production container definitions
├── .dockerignore               # Container build optimization config
├── .gitignore                  # Git tracking rules
├── analysis.py                 # Standalone data cleaning & metrics calculation script
├── app.py                      # Interactive Streamlit frontend UI
└── results/                    # Generated analytical output artifacts
    ├── top_cuisines.json       # Detailed summary results & distribution statistics
    ├── top_cuisines_chart.html # Interactive Plotly HTML chart
    └── top_cuisines_chart.png  # High-resolution static visualization
```

---

## 🤝 Contributing & License
Developed as part of AI/ML Data Analytics task execution. Feel free to fork, submit pull requests, or explore custom dataset modifications!

*Powered by Google Antigravity & Advanced Agentic AI Engineering.*
