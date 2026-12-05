import subprocess

def ist_internet_verbunden():
    try:
        subprocess.check_call(['ping', '-c', '1', 'google.com'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except subprocess.CalledProcessError:
        return False

if __name__ == "__main__":
    if ist_internet_verbunden():
        print("Internetverbindung ist vorhanden.")
    else:
        print("Keine Internetverbindung.")
