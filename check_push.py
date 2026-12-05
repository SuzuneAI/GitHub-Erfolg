import subprocess

def check_push():
    result = subprocess.run("git push", capture_output=True, text=True)
    if result.returncode == 0:
        print("Push erfolgreich!")
        return True
    else:
        print("Push fehlgeschlagen:", result.stderr)
        return False

if __name__ == "__main__":
    check_push()
