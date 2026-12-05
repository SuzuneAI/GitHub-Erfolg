import requests

# Ersetze 'YOUR_GITHUB_TOKEN' durch dein persönliches GitHub-Token
TOKEN = 'YOUR_GITHUB_TOKEN'
REPO_OWNER = 'SuzuneAI'
REPO_NAME = 'GitHub-Erfolg'

headers = {
    'Authorization': f'token {TOKEN}',
    'Accept': 'application/vnd.github.v3+json'
}

url = f'https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}'

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()  # Wirft eine Ausnahme für ungültige Statuscodes
    data = response.json()
    print(f'Repository {REPO_NAME} gefunden!')
    print(f'Beschreibung: {data.get("description", "Keine Beschreibung")}')
except requests.exceptions.RequestException as e:
    print(f'Fehler beim Abrufen des Repository: {e}')
except Exception as e:
    print(f'Ein unerwarteter Fehler ist aufgetreten: {e}')
