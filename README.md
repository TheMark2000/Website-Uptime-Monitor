# Website Uptime Monitor

A Python tool that checks a list of websites on a schedule, logs every result, alerts me on Telegram when a site goes down, and shows live status on a dark, dial-based dashboard.

![Dashboard screenshot](dashboard.png)

## Features

- Checks any number of sites listed in a plain text file
- Logs time, status, HTTP code and response time to a CSV file
- Sends a Telegram alert when a site fails 2 checks in a row, which avoids false alarms from one slow response
- Sends a recovery alert when the site comes back up
- Live dashboard with an uptime dial for each site, the latest response time inside each dial, and separate UP and DOWN tables
- One command starts everything

## How it works

1. `monitor.py` reads `sites.txt`, requests each site, and appends the results to `results.csv` every 5 minutes.
2. If a site fails twice in a row, the monitor sends a Telegram message.
3. `dashboard.py` reads `results.csv` every few seconds and draws the dials and tables with Streamlit and Plotly.
4. `start.py` launches both together.

## Project files

| File | What it does |
|---|---|
| `monitor.py` | Checks the sites, logs results, sends alerts |
| `dashboard.py` | Streamlit dashboard |
| `start.py` | Starts the monitor and dashboard together |
| `sites.txt` | The sites to check, one URL per line |
| `config_example.py` | Template for the Telegram settings |
| `requirements.txt` | Python packages needed |

`results.csv` is created automatically on the first run.

## Setup

1. Install the packages:

   ```
   pip install -r requirements.txt
   ```

2. Create a Telegram bot with **@BotFather** and copy its token. Get your chat ID from **@userinfobot**. Send your new bot a message first, or it can't message you.

3. Copy the template and fill in your values:

   ```
   copy config_example.py config.py
   ```

   On Mac or Linux, use `cp` instead of `copy`. Then edit `config.py` and add your bot token and chat ID. This file is ignored by Git, so your token stays private.

4. Edit `sites.txt` and add the sites you want to monitor.

## Run

```
python start.py
```

The dashboard opens in your browser, and the monitor runs alongside it. Press **Ctrl + C** to stop both.

## Notes and limits

- Sites are checked one after another, so a round with several dead sites takes longer. Checking in parallel would be a future improvement.
- It runs only while your computer and terminal are on. For 24/7 monitoring it would need to run on a server.
- The uptime dials show the last 20 checks for each site.

## Built with

Python, requests, pandas, Streamlit, Plotly

## Author

Built by Mark Mutio Paul. [Portfolio](https://themark2000.github.io/Mark_M_Portfolio/)
