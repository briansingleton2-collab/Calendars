from http.server import BaseHTTPRequestHandler
import json
import requests
from datetime import datetime

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        API_URL = "https://metal-api.sportninja.net/v1/schedules/NeR6L5L5p7Fkd2IV/games"

        params = {
            "team_id": "hD6XVJZL4EgXsaHm",
            "exclude_cancelled_games": 1,
            "starts_after": "2026-01-01T00:00:00-08:00",
            "starts_before": "2027-01-01T00:00:00-08:00",
            "order": "asc"
        }

        response = requests.get(API_URL, params=params)
        games = response.json()

        if isinstance(games, dict):
            games = games.get("games", [])

        ics = "BEGIN:VCALENDAR\nVERSION:2.0\n"

        for game in games:
            try:
                start = datetime.fromisoformat(game["starts_at"]).strftime("%Y%m%dT%H%M%S")
                end = datetime.fromisoformat(game["ends_at"]).strftime("%Y%m%dT%H%M%S")

                home = game["home_team"]["name"]
                away = game["away_team"]["name"]
                location = game.get("venue", {}).get("name", "Great Park Ice")

                ics += f"""BEGIN:VEVENT
SUMMARY:{home} vs {away}
DTSTART:{start}
DTEND:{end}
LOCATION:{location}
END:VEVENT
"""
            except:
                continue

        ics += "END:VCALENDAR"

        self.send_response(200)
        self.send_header("Content-type", "text/calendar")
        self.end_headers()
        self.wfile.write(ics.encode())
