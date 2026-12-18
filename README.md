# Earthquake Explorer

Students can explore USGS earthquakes by location, magnitude and depth. Sign in to search, compare monitoring networks, edit local records or ask a question about the data.

## Run in the CST1510_CW2 folder

Use your activated Python environment.

    python -m pip install -r requirements.txt
    python load_data.py
    python -m streamlit run main.py

Register on the home page and log in. The included CSV contains 100 earthquake records from the [USGS earthquake API](https://earthquake.usgs.gov/fdsnws/event/1/query). Times are UTC. Depth is in kilometres.

For fresh data, run python fetch_data.py to request the latest 100 events of magnitude 2.5 or higher from the [USGS API](https://earthquake.usgs.gov/fdsnws/event/1/query). Running python load_data.py again replaces edited records with the CSV and imports any new Week 9 users. Back up edits first.

## Optional AI chat

Copy .streamlit/secrets.toml.example to .streamlit/secrets.toml and enter your Groq key there. Restart Streamlit. For OpenAI, switch AI_PROVIDER in app_model/ai.py and use a matching key. Questions, history, summary statistics and five sample records go to that provider. Keep personal data out of records and chat. Never commit keys, users.txt or app.db.

## Project files

| File | Purpose |
|---|---|
| fetch_data.py | Fetch and clean events |
| load_data.py | Populate SQLite |
| main.py and pages/ | Login, data, dashboard, editing and chat |
| app_model/ | Database, accounts, session, earthquake analysis class and AI helpers |
| tests/ | Run python -m pytest with temporary databases and a fake AI client |

## Tests

Run `python -m pytest -q` in the project folder. Tests use temporary databases and a fake AI client so they do not require an API key or alter the real data.

## Development

Week 8 fetched external data; Week 9 added bcrypt authentication; Week 10 moved data and users to SQLite; Week 11 added Streamlit pages; Week 12 added optional AI chat and tests. This final version adds an analysis class and handles a missing records table.
