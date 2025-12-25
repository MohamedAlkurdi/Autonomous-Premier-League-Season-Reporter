import pandas as pd
from fpdf import FPDF
import os

def export_to_excel_report(season):
    file_paths = {
        "Fixtures": f'./extracted_data/pl_fixtures_{season}.csv',
        "Away Performance": f'./output_data/{season}_away_performance.csv',
        "Home Performance": f'./output_data/{season}_home_performance.csv',
        "Home vs Away Comparison": f'./output_data/{season}_home_vs_away_performance.csv'
    }
    
    output_path = f'./deliverables/{season}_report.xlsx'

    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        for sheet_name, path in file_paths.items():
            try:
                temp_df = pd.read_csv(path)
                # writing a single sheet
                temp_df.to_excel(writer, sheet_name=sheet_name, index=False)
            except FileNotFoundError:
                print(f"Warning: File not found at {path}. Skipping...")

    print(f"\nSuccessfully exported combined report to: {output_path}")


def generate_pdf_report(season, squads):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.add_page()
    pdf.set_font("Arial", 'B', 25)
    pdf.cell(200, 40, txt=f"Premier League Analysis: {season}", ln=True, align='C')
    
    summary_path = "./league_performance_summary/"
    home_sum = f"{summary_path}{season}_league_performance_home.png"
    away_sum = f"{summary_path}{season}_league_performance_away.png"
    
    if os.path.exists(home_sum):
        pdf.set_font("Arial", 'B', 12)
        pdf.image(home_sum, x=15, y=50, w=160)
        
    if os.path.exists(away_sum):
        pdf.set_y(170) 
        pdf.set_font("Arial", 'B', 12)
        pdf.image(away_sum, x=15, y=160, w=160)

    # each squad will have its dtats and trend plots in a single page.
    for squad in squads:
        pdf.add_page()
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(200, 10, txt=f"Squad Report: {squad}", ln=True, align='L')
        
        trend_path = f"./trend_plots/{season}_{squad}.png"
        stats_path = f"./home_vs_away_performance_visuals/{season}_{squad}.png"
        
        if os.path.exists(trend_path):
            pdf.image(trend_path, x=10, y=30, w=190)
        
        if os.path.exists(stats_path):
            pdf.image(stats_path, x=25, y=130, w=160)

    output_pdf = f"./deliverables/{season}_Visual_Report.pdf"
    pdf.output(output_pdf)
    print(f"PDF Report generated: {output_pdf}")