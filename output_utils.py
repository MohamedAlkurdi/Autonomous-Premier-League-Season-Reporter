import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def visualize_overall_league_performance(performance_data, season, is_home=False):
    performance_data = performance_data.sort_values('matches_won', ascending=True)
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    performance_data[['matches_won', 'matches_lost', 'matches_draw']].plot(
        kind='barh', 
        ax=ax,
        width=0.8,
        color=['#2ecc71', '#e74c3c', '#95a5a6']
    )

    file_identifier = "home" if is_home else "away"
    ax.set_title(f'Premier League {file_identifier.capitalize()} Performance', fontsize=15, pad=20)
    ax.set_xlabel('Number of Matches', fontsize=12)
    ax.set_ylabel('Squad', fontsize=12)
    ax.legend(['Wins', 'Losses', 'Draws'], loc='lower right')

    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    plt.savefig(f"./league_performance_summary/{season}_league_performance_{file_identifier}.png")
    
    plt.close(fig) 
    return None

def visualize_squad_trend(squad_name, trend_df, season):
    fig, ax = plt.subplots(figsize=(12, 5))
    
    rolling = trend_df['goals'].rolling(window=3).mean()
    ax.plot(trend_df.index, rolling, label='3-Match Rolling Goals', 
            color='#3498db', linewidth=3, alpha=0.8)
    
    colors = ['#2ecc71' if row.is_win else '#e74c3c' for i, row in trend_df.iterrows()]
    ax.scatter(trend_df.index, trend_df['goals'], c=colors, s=100, zorder=5, edgecolors='white', label='Match Result')

    ax.set_title(f'{squad_name} Performance Trend', fontsize=16, fontweight='bold', pad=20)
    ax.set_ylabel('Goals Scored', fontsize=12)
    ax.set_xlabel('Match Date', fontsize=12)
    ax.legend()
    
    plt.grid(axis='y', linestyle='--', alpha=0.3)
    plt.tight_layout()
    
    path = f'./trend_plots/{season}_{squad_name}.png'
    plt.savefig(path)
    
    plt.close(fig) 
    return None

def visualize_squad_stats(squad_name, df, season):
    squad_data = df[df['squad'] == squad_name].iloc[0]
    
    home_stats = [squad_data['home_won_matches'], squad_data['home_lost_matches'], squad_data['home_draw_matches']]
    away_stats = [squad_data['away_won_matches'], squad_data['away_lost_matches'], squad_data['away_draw_matches']]
    
    categories = ['Won', 'Lost', 'Draw']
    x = np.arange(len(categories)) 
    width = 0.35 

    fig, ax = plt.subplots(figsize=(10, 6))

    rects1 = ax.bar(x - width/2, home_stats, width, label='Home', color='#3498db')
    rects2 = ax.bar(x + width/2, away_stats, width, label='Away', color='#e67e22')

    ax.set_ylabel('Total Number of Matches')
    ax.set_title(f'Home vs Away stats: {squad_name}', fontsize=15, pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.legend()

    ax.bar_label(rects1, padding=3)
    ax.bar_label(rects2, padding=3)

    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    
    path = f"./home_vs_away_performance_visuals/{season}_{squad_name}.png"
    plt.savefig(path)
    
    plt.close(fig) 
    return None

def create_perforamnce_datasets(df, season):
    goals = df['Score'].str.split('–', expand=True).astype(int)
    df['HomeGoals'] = goals[0]
    df['AwayGoals'] = goals[1]

    df['is_win'] = df['HomeGoals'] > df['AwayGoals']
    df['is_loss'] = df['HomeGoals'] < df['AwayGoals']
    df['is_draw'] = df['HomeGoals'] == df['AwayGoals']

    home_performance = df.groupby('Home').agg(
        matches_won=('is_win', 'sum'),
        matches_lost=('is_loss', 'sum'),
        matches_draw=('is_draw', 'sum'),
        matches_count=('Home', 'count')
    )

    away_performance = df.groupby('Away').agg(
        matches_won=('is_win', 'sum'),
        matches_lost=('is_loss', 'sum'),
        matches_draw=('is_draw', 'sum'),
        matches_count=('Home', 'count')
    )

    home_performance['mostly_wins'] = home_performance['matches_won'] > (home_performance['matches_lost'] + home_performance['matches_draw'])
    away_performance['mostly_wins'] = away_performance['matches_won'] > (away_performance['matches_lost'] + away_performance['matches_draw'])

    home_performance.to_csv(f"./output_data/{season}_home_performance.csv")
    away_performance.to_csv(f"./output_data/{season}_away_performance.csv")
    
    return home_performance, away_performance

def preprocess_input(data_path):
    df = pd.read_csv(data_path)
    df = df.dropna(subset=['Score'])
    df = df.drop(columns=['Notes'], errors='ignore')
    return df

def extract_trends(df):
    trends = {}
    squads = df['Home'].unique()
    for s in squads:
        trend = df[df[['Home', 'Away']].isin([s]).any(axis=1)].copy()
        trend['Date'] = pd.to_datetime(trend['Date'])

        scores = trend['Score'].str.split('–', expand=True).astype(int)

        is_home = (trend['Home'] == s)
        trend['goals'] = np.where(is_home, scores[0], scores[1])
        trend['opp_goals'] = np.where(is_home, scores[1], scores[0])
        trend['is_home'] = is_home
        trend['is_win'] = trend['goals'] > trend['opp_goals']

        trend = trend[['Date', 'goals', 'is_home', 'is_win']].sort_values('Date').set_index('Date')
        trends[s] = trend
    return trends

def home_vs_away_comprehensive_comparision_report(home_performance, away_performance, season):
    away_performance = away_performance.reset_index()
    home_performance = home_performance.reset_index()
    home_vs_away = home_performance[['Home', 'matches_won', 'matches_lost', 'matches_draw', 'matches_count']].copy()
    home_vs_away.columns = ['squad', 'home_won_matches', 'home_lost_matches', 'home_draw_matches', 'home_total']

    home_vs_away = home_vs_away.merge(
        away_performance[['Away', 'matches_won', 'matches_lost', 'matches_draw', 'matches_count']], 
        left_on='squad', 
        right_on='Away', 
        how='outer'
    ).fillna(0)

    home_vs_away = home_vs_away.rename(columns={
        'matches_won': 'away_won_matches',
        'matches_lost': 'away_lost_matches',
        'matches_draw': 'away_draw_matches',
        'matches_count': 'away_total'
    })

    home_vs_away['total_matches'] = home_vs_away['home_total'] + home_vs_away['away_total']

    final_df = home_vs_away[[
        'squad', 
        'home_won_matches', 'home_lost_matches', 'home_draw_matches',
        'away_won_matches', 'away_lost_matches', 'away_draw_matches',
        'total_matches'
    ]]

    final_df.to_csv(f'./output_data/{season}_home_vs_away_performance.csv')
    return final_df
