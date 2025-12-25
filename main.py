from scraper import *
from output_utils import * 
from export import *

season = '2024-2025' # you can change it, examples: 2020-2021, 2009-2010, stc.

if __name__ == "__main__":
    scrape_data(season)
    
    data_path = f'./extracted_data/pl_fixtures_{season}.csv'
    df = preprocess_input(data_path)
    home_performance, away_performance = create_perforamnce_datasets(df, season)
    visualize_overall_league_performance(home_performance, season, is_home=True)
    visualize_overall_league_performance(away_performance, season)
    trends = extract_trends(df)

    for key, trend in trends.items():
        visualize_squad_trend(key, trend, season)

    final_df = home_vs_away_comprehensive_comparision_report(home_performance, away_performance, season)
    
    squads =trends.keys()
    for squad in squads:
        visualize_squad_stats(squad, final_df, season)
    
    generate_pdf_report(season, squads)
    
    export_to_excel_report(season)