from .celery_app import app
import time

@app.task(name="tasks.health_check")
def health_check():
    return {"status": "ok", "worker": "active"}

@app.task(name="tasks.scrape_measurements")
def scrape_measurements(country_code: str):
    # Placeholder for scraping logic
    print(f"Scraping measurements for {country_code}...")
    time.sleep(2) # Simulate work
    return {"country": country_code, "measurements_found": 0}
