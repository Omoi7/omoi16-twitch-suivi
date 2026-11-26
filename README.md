# Suivi Twitch d'omoi16

Toutes les 5 minutes, GitHub Actions regarde si la chaîne Twitch **omoi16** est en live et, si oui, note le nombre de
spectateurs dans `data/twitch_suivi.json`. Ces relevés servent à calculer la moyenne de spectateurs par live dans
Studio omoi16 (Twitch ne fournit pas cette moyenne par son API).

- Lecture seule, informations publiques uniquement (jeton d'application, aucun accès au compte).
- Les clés de l'appli Twitch sont dans les secrets chiffrés du dépôt, jamais dans le code.
- Si GitHub met le relevé en pause (60 jours sans activité) : onglet **Actions** → « Suivi Twitch » → **Enable workflow**.
