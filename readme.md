
# Autonomous Premier League Season Reporter

A comprehensive data pipeline that scrapes Premier League fixtures, processes squad performance metrics, and generates visual reports in both **Excel** and **PDF** formats.

## 🚀 Features

* **Web Scraping:** Automated extraction of match results from FBRef using Playwright and BeautifulSoup.
* **Data Processing:** Vectorized Pandas logic to calculate Home/Away wins, losses, draws, and goals.
* **Trend Analysis:** Rolling goal averages and performance tracking for every squad.
* **Visualizations:** * League-wide performance horizontal bar charts.
* Squad-specific goal trends over time.
* Side-by-side Home vs. Away performance comparisons.


* **Multi-Format Export:** Detailed multi-sheet Excel reports and a structured PDF "Yearbook."

## 📁 Project Structure

```text
.
├── main.py                # Entry point: Orchestrates the full pipeline
├── scraper.py             # Playwright logic to fetch live data
├── output_utils.py        # Data processing and Matplotlib visualizations
├── export.py              # Logic for Excel and PDF report generation
├── extracted_data/        # Raw CSV fixtures
├── output_data/           # Processed performance CSVs
├── trend_plots/           # Individual squad trend images
├── league_performance_summary/ # Overall league charts
├── deliverables/          # Final Excel and PDF reports
└── home_vs_away_performance_visuals/ # Comparison charts
```

## 🛠️ Installation

1. **Clone the repository** and navigate to the project folder.
2. **Install dependencies**:
```bash
pip install pandas playwright beautifulsoup4 matplotlib numpy openpyxl fpdf2

```


3. **Install Playwright Browsers**:
```bash
playwright install chromium

```

## 📊 How It Works

1. **Scrape**: `scraper.py` navigates to FBRef, extracts the scores table, and saves it as a CSV.
2. **Process**: `create_performance_datasets` calculates metrics for both Home and Away contexts.
3. **Analyze**: `extract_trends` builds a time-series history for each team.
4. **Visualize**: Matplotlib generates plots for the league summary and individual team form.
5. **Export**:
* **Excel**: A single `.xlsx` file containing sheets for Fixtures, Home Perf, Away Perf, and Comparisons.
* **PDF**: A multipage report featuring a league summary and dedicated pages for every team.


## 🏃 Usage

Simply run the main script to start the pipeline:

```bash
python main.py

```

*Note: You can change the `season` variable in `main.py` (e.g., `'2023-2024'`) to analyze historical data.*

## 📝 Requirements

* Python 3.8+
* Chromium (via Playwright)
* Standard Data Science Stack: Pandas, Matplotlib, Numpy

## Design Decisions & Tradeoffs

- Playwright was used instead of requests due to FBRef bot protection.
- Data is collected at a low frequency to respect source stability.
- Rolling averages (3 matches) were chosen to smooth short-term volatility.
- Visualization focuses on interpretability over statistical complexity.

⚠️ This project is for educational and analytical purposes.
All data is collected from publicly accessible pages at low frequency.
