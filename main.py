import subprocess

def check_git_push():
    try:
        result = subprocess.run(['git', 'push'], capture_output=True, text=True, check=True)
        print("Git Push erfolgreich!")
        # Hier könntest du eine Discord-Nachricht senden
        return True
    except subprocess.CalledProcessError as e:
        print(f"Git Push fehlgeschlagen: {e}")
        # Hier könntest du eine Discord-Nachricht senden
        return False

if __name__ == "__main__":
    # Ändere hier etwas, damit es committet werden kann!
    print("Ändere diese Zeile!")
    if check_git_push():
        print("Alles ist gut!")
    else:
        print("Es gab ein Problem!")
