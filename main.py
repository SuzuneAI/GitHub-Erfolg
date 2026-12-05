import os
import subprocess
import discord


def commit_and_push():
    try:
        # Überprüfen, ob es Änderungen gibt
        result = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True, check=True)
        if not result.stdout.strip():
            print("Keine Änderungen zum Committen.")
            return False

        # Änderungen committen
        subprocess.run(['git', 'add', '.'], check=True)
        subprocess.run(['git', 'commit', '-m', 'Automatisches Commit'], check=True)

        # Änderungen pushen
        subprocess.run(['git', 'push'], check=True)

        print("Commit und Push erfolgreich.")
        return True

    except subprocess.CalledProcessError as e:
        print(f"Fehler beim Commit oder Push: {e}")
        return False

def check_repo_exists():
    try:
        subprocess.run(['git', 'remote', 'get-url', 'origin'], check=True, capture_output=True)
        return True
    except subprocess.CalledProcessError:
        return False


if __name__ == "__main__":
    if check_repo_exists():
        if commit_and_push():
            print("Commit und Push erfolgreich, nya!")
        else:
            print("Es gab einen Fehler.")
    else:
        print("Repository existiert nicht.")
