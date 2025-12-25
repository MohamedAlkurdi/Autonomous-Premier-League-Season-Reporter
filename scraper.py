import pandas as pd
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

def scrape_data(season):
    source_path = f'https://fbref.com/en/comps/9/{season}/schedule/{season}-Premier-League-Scores-and-Fixtures'
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        print("navigating")
        page.goto(source_path, wait_until="domcontentloaded")
        
        page.wait_for_selector("table.stats_table")
        
        content = page.inner_html('.table_container')
        soup = BeautifulSoup(content, 'html.parser')
        
        table = soup.find('table', {'class': 'stats_table'})
        
        header_cells = table.find('thead').find_all('tr')[-1].find_all('th')
        headers = [th.get_text(strip=True) for th in header_cells]
        
        rows_data = []
        tbody = table.find('tbody')
        
        for tr in tbody.find_all('tr'):
            if 'spacer' in tr.get('class', []) or 'thead' in tr.get('class', []):
                continue
            
            row_dict = {}
            
            gw_cell = tr.find('th')
            if gw_cell:
                row_dict[headers[0]] = gw_cell.get_text(strip=True)
            
            cells = tr.find_all('td')
            for i, td in enumerate(cells):
                if (i + 1) < len(headers):
                    col_name = headers[i + 1]
                    row_dict[col_name] = td.get_text(strip=True)
            
            if row_dict:
                rows_data.append(row_dict)

        df = pd.DataFrame(rows_data)
        df.to_csv(f'./extracted_data/pl_fixtures_{season}.csv', index=False)
        
        print(f"success")
        browser.close()
