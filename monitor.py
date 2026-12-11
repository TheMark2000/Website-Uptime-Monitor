import requests
import csv
from datetime import datetime
import time
import os

from config import BOT_TOKEN, CHAT_ID

def send_alert(message):
    api = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        requests.post(api, data={"chat_id":CHAT_ID, "text":message})
    except requests.RequestException:
        print("Could not send alert")
fail_counts={}
def run_checks():
    with open("sites.txt") as f:
        sites=[line.strip() for line in f if line.strip()]

    rows=[]

    for url in sites:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        code = ""
        start = time.time()
        try:
            response = requests.get(url, timeout=10)
            seconds = round(response.elapsed.total_seconds(), 2)
            status = "UP"
            code = response.status_code
            if fail_counts.get(url,0)>=2:
                send_alert(f"🟢{url} is back UP")
            fail_counts[url]=0
        except requests.RequestException:
            seconds = round(round(time.time() - start), 2)
            status = "DOWN"
            fail_counts[url] = fail_counts.get(url, 0) + 1
            if fail_counts[url] == 2:
                send_alert(f"🔴{url} is DOWN")
        print(url, status, code, seconds)
        rows.append([now, url, status, code, seconds])
    file_exists = os.path.exists("results.csv")
    with open("results.csv","a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Time","URL","Status","Code","Seconds"])
        writer.writerows(rows)
while True:
    run_checks()
    print("Waiting for 5 minutes")
    time.sleep(300)