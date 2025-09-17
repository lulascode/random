import pyautogui
import time
import sys
import os

buttons = ['windows.png','power.png','sleep.png']
mousespeed = 0.1


def resource_path(relative_path):
    """Ermittelt den absoluten Pfad für Ressourcen, auch wenn als EXE gepackt."""
    try:
        # PyInstaller erstellt temporären Ordner und speichert Pfad darin in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)



try:
    print("Hacking the Mainframe in 3...")
    time.sleep(1)
    print("Hacking the Mainframe in 2...")
    time.sleep(1)
    print("Hacking the Mainframe in 1...")
    time.sleep(1)



    for button in buttons:
        print(f"Suche nach {button}...")
        time.sleep(1)  # Kurze Pause zwischen den Suchvorgängen
        button_path = resource_path(os.path.join('buttons', button))

        location = pyautogui.locateCenterOnScreen(button_path, confidence=0.88)
        
        if location:
            print(f"{button} gefunden bei: {location}")
            pyautogui.moveTo(location, duration=mousespeed)
            pyautogui.leftClick()
            print(f"Linksklick auf {button} ausgeführt.")
        else:
            print(f"{button} nicht gefunden!")

    pyautogui.leftClick()
    print(f"Linksklick auf {button} ausgeführt.")

except Exception as e:
    import traceback
    with open("error.log", "w") as f:
        f.write(traceback.format_exc())
    print("Ein Fehler ist aufgetreten. Siehe error.log.")
    print("Error: ", e)
    time.sleep(5)