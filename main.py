import os
import subprocess


def commit_and_push():
    try:
        # Überprüfen, ob es Änderungen gibt
        result = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True, check=True)
        if result.stdout.strip() == "":
            print("Keine Änderungen zum Committen.")
            return

        # Änderungen committen
        subprocess.run(['git', 'add', '.'], check=True)
        subprocess.run(['git', 'commit', '-m', 'Automatisches Commit'], check=True)

        # Änderungen pushen
        subprocess.run(['git', 'push'], check=True)

        print("Commit und Push erfolgreich.")

    except subprocess.CalledProcessError as e:
        print(f"Fehler beim Commit oder Push: {e}")


if __name__ == "__main__":
    commit_and_push()
