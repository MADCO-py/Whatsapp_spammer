import keyboard
import pyautogui
import time
import threading

running = False  # controla si el script sigue activo

# ===== TEXTO =====
script = """
ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ

ZZZZ



"""

lines = [line.strip() for line in script.split("\n") if line.strip()]


def enviar_script():
    global running
    
    if running:
        return  # evita múltiples ejecuciones
    
    running = True
    print("Iniciando en 3 segundos...")
    time.sleep(3)

    for line in lines:
        if not running:
            print("⛔ Programa detenido")
            return
        
        pyautogui.write(line, interval=0.02)
        pyautogui.press("enter")
        time.sleep(0.25)

    running = False
    print("✅ Mensajes enviados")


def detener_script():
    global running
    running = False
    print("🚨 STOP activado")


# ===== HOTKEYS =====
keyboard.add_hotkey("F8", lambda: threading.Thread(target=enviar_script).start())
keyboard.add_hotkey("F9", detener_script)

print("F8 = Iniciar")
print("F9 = Detener inmediatamente")

keyboard.wait()