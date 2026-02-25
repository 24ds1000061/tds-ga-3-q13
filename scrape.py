from playwright.sync_api import sync_playwright

def scrape_seed(seed):
    url = f"https://sanand0.github.io/tdsdata/js_table/?seed={seed}"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        # Wait for tables to load
        page.wait_for_selector("table")
        
        # Extract all numbers from all table cells
        cells = page.query_selector_all("td")
        total = 0
        for cell in cells:
            text = cell.inner_text().strip()
            try:
                val = float(text)
                total += val
            except ValueError:
                continue
        
        browser.close()
        return total

if __name__ == "__main__":
    seeds = range(14, 24)
    grand_total = 0
    for s in seeds:
        t = scrape_seed(s)
        print(f"Seed {s}: {t}")
        grand_total += t
    print(f"Total: {grand_total}")
