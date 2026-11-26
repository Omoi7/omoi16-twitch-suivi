"""Relevé des spectateurs Twitch d'omoi16, lancé toutes les 5 minutes par GitHub Actions.

Si la chaîne est en live, ajoute [heure UTC, nombre de spectateurs] dans data/twitch_suivi.json.
Utilise uniquement un jeton d'application (Client ID + Secret, stockés dans les secrets chiffrés du dépôt) :
aucun accès au compte Twitch, seulement des informations publiques. Lecture seule.
"""
import json
import os
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

CHAINE = os.environ.get("TWITCH_CHAINE", "omoi16")
DONNEES = Path(__file__).parent / "data" / "twitch_suivi.json"


def jeton_appli(cid, secret):
    corps = urllib.parse.urlencode({"client_id": cid, "client_secret": secret, "grant_type": "client_credentials"}).encode()
    with urllib.request.urlopen(urllib.request.Request("https://id.twitch.tv/oauth2/token", data=corps), timeout=20) as r:
        return json.load(r)["access_token"]


def live_en_cours(cid, jeton):
    req = urllib.request.Request(f"https://api.twitch.tv/helix/streams?user_login={CHAINE}",
                                 headers={"Authorization": f"Bearer {jeton}", "Client-Id": cid})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r).get("data", [])
    return data[0] if data else None


def main():
    cid, secret = os.environ["TWITCH_CLIENT_ID"], os.environ["TWITCH_CLIENT_SECRET"]
    x = live_en_cours(cid, jeton_appli(cid, secret))
    maintenant = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not x:
        print(f"{maintenant} : pas en direct")
        return
    donnees = json.loads(DONNEES.read_text(encoding="utf-8")) if DONNEES.exists() else {"lives": {}}
    live = donnees["lives"].setdefault(x["id"], {"debut": x["started_at"], "titre": x["title"], "jeu": x["game_name"],
                                                 "releves": []})
    live["titre"], live["jeu"] = x["title"], x["game_name"]
    live["releves"].append([maintenant, x["viewer_count"]])
    DONNEES.parent.mkdir(exist_ok=True)
    DONNEES.write_text(json.dumps(donnees, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{maintenant} : en direct, {x['viewer_count']} spectateurs ({x['game_name']})")


if __name__ == "__main__":
    main()
