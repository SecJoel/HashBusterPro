#!/usr/bin/env python3

"""
HASH BUSTER PRO.
Herramienta para cracking de hashes automatizado con hashcat.
"""

import sys
import os
import argparse
import subprocess
import shutil
import time

# --- Configuración de Colores ---
class Color:
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    WHITE = '\033[97m'
    YELLOW = '\033[93m'
    BOLD = '\033[1m'
    END = '\033[0m'

# --- Banner (MANTENIDO INTACTO) ---
def print_banner():
    print(f"{Color.RED}{Color.BOLD}")
    print("██╗  ██╗ █████╗ ███████╗██╗  ██╗    ██████╗ ██╗    ██╗███████╗████████╗███████╗██████╗ ")
    print("██║  ██║██╔══██╗██╔════╝██║  ██║    ██╔══██╗██║    ██║██╔════╝╚══██╔══╝██╔════╝██╔══██╗")
    print("███████║███████║███████╗███████║    ██████╔╝██║    ██║███████╗   ██║   █████╗  ██████╔╝")
    print("██╔══██║██╔══██║╚════██║██╔══██║    ██╔══██╗██║    ██║╚════██║   ██║   ██╔══╝  ██╔══██╗")
    print("██║  ██║██║  ██║███████║██║  ██║    ██████╔╝╚██████╔╝███████║   ██║   ███████╗██║  ██║")
    print("╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝")
    print(f"{Color.END}")

    logo = f"""{Color.WHITE}
                    █  █  █     █  █  █
                  █████████████████████████
                 ██═══════════════════════██
                ██║     █████████████     ║██
                ██║    ██           ██    ║██
                ██║    ██   ███ █   ██    ║██
                ██║    ██   █████   ██    ║██
                ██║     ██         ██     ║██
                ██║      ███████████      ║██
                ██║                       ║██
                ╚███████████████████████████╝
    {Color.YELLOW}
                                              [  w i t h   h a s h c a t  ]
    {Color.END}"""
    print(logo)

# --- SISTEMA DE NOTIFICACIONES Y SONIDO ---
def send_notification(title, message, is_success=True):
    if is_success:
        icon = "security-high"
        urgency = "critical"
        sound_file = "/usr/share/sounds/freedesktop/stereo/complete.oga"
    else:
        icon = "dialog-error"
        urgency = "normal"
        sound_file = "/usr/share/sounds/freedesktop/stereo/dialog-error.oga"

    try:
        subprocess.run(["notify-send", "-u", urgency, "-i", icon, title, message], stderr=subprocess.DEVNULL)
    except Exception:
        pass 

    sound_played = False
    if shutil.which("paplay") and os.path.isfile(sound_file):
        try:
            subprocess.run(["paplay", sound_file], stderr=subprocess.DEVNULL)
            sound_played = True
        except Exception:
            pass

    if not sound_played:
        if is_success:
            print('\a'); time.sleep(0.2); print('\a'); time.sleep(0.2); print('\a')
        else:
            print('\a')

# --- Base de Datos de Algoritmos Mejorada ---
def analyze_hash(hash_str):
    """
    Identifica el hash por longitud o por prefijos de sal ($).
    """
    length = len(hash_str)
    
    # Detección por prefijos (Hashes con Sal)
    if hash_str.startswith("$1$"): return ("MD5 (Unix)", "500")
    if hash_str.startswith("$2y$") or hash_str.startswith("$2a$"): return ("BCrypt", "3200")
    if hash_str.startswith("$5$"): return ("SHA-256 (Unix)", "7400")
    if hash_str.startswith("$6$"): return ("SHA-512 (Unix)", "1800")
    if hash_str.startswith("$apr1$"): return ("MD5 (Apache)", "1600")

    # Detección por longitud (Hashes planos)
    algo_map = {
        32:  ("MD5 / NTLM", "CHECK_32"), # Requiere verificación extra
        40:  ("SHA-1", "100"),
        56:  ("SHA-224", "1300"),
        64:  ("SHA-256", "1400"),
        96:  ("SHA-384", "10800"),
        128: ("SHA-512", "1700")
    }
    
    res_name, res_mode = algo_map.get(length, (None, None))
    
    # Lógica especial para 32 caracteres (MD5 vs NTLM)
    if res_mode == "CHECK_32":
        if any(c.isupper() for c in hash_str):
            return ("NTLM (Windows)", "1000")
        else:
            return ("MD5", "0")
            
    return res_name, res_mode

# --- MODO 1: Solo Identificar ---
def identify_only(target, is_file=False):
    sample_hash = target
    source_msg = "Texto Plano"
    
    if is_file:
        try:
            with open(target, 'r') as f:
                lines = [l.strip() for l in f if l.strip()]
                if lines:
                    sample_hash = lines[0]
                    source_msg = f"Archivo ({len(lines)} hashes)"
        except: pass

    name, mode = analyze_hash(sample_hash)
    length = len(sample_hash)
    
    print(f"{Color.BLUE}[*] MODO ANÁLISIS ACTIVADO{Color.END}")
    print(f"{Color.BLUE}{'-'*60}{Color.END}")
    print(f"Origen        : {source_msg}")
    print(f"Muestra       : {sample_hash}")
    print(f"Longitud      : {length} caracteres")
    
    if name:
        print(f"Formato       : {Color.GREEN}{Color.BOLD}{name}{Color.END}")
        print(f"Modo Hashcat  : {mode}")
        print(f"\n{Color.YELLOW}[TIP] Para romperlo, usa:{Color.END}")
        print(f"python3 hash_buster.py {target} /ruta/diccionario.txt")
    else:
        print(f"{Color.RED}[!] Formato Desconocido o Complejo.{Color.END}")
    
    print(f"{Color.BLUE}{'-'*60}{Color.END}")

# --- MODO 2: Identificar y Atacar ---
def run_attack(target, wordlist_path, is_file=False):
    sample_hash = target
    attack_target = target

    if is_file:
        try:
            with open(target, 'r') as f:
                line = f.readline().strip()
                if line: sample_hash = line
        except: sys.exit(1)
    
    name, mode = analyze_hash(sample_hash)
    
    print(f"{Color.BLUE}[*] Iniciando Hash Buster Pro...{Color.END}")
    
    if not mode:
        print(f"{Color.RED}[!] Error: No se pudo identificar el tipo de hash.{Color.END}")
        sys.exit(1)
    
    print(f"{Color.BLUE}[i] Formato Detectado: {Color.END}{Color.BOLD}{name} (Modo: {mode}){Color.END}")

    if not shutil.which("hashcat"):
        print(f"{Color.RED}[!] Error: Hashcat no está instalado en el sistema.{Color.END}")
        sys.exit(1)

    print(f"{Color.YELLOW}[*] Crackeando... Esto puede tardar. Te avisaré al terminar.{Color.END}")

    # Comando de ataque
    command_attack = ["hashcat", "-m", mode, "-a", "0", attack_target, wordlist_path, "--force", "--quiet"]
    # Comando para mostrar resultado
    command_check = ["hashcat", "-m", mode, attack_target, "--show"]

    try:
        # 1. Ejecución silenciosa del ataque
        subprocess.run(command_attack, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # 2. Obtención de resultados
        result = subprocess.run(command_check, capture_output=True, text=True)
        output = result.stdout.strip()

        print(f"\n{Color.BLUE}{'='*60}{Color.END}")

        if output:
            lines = output.splitlines()
            print(f"{Color.GREEN}{Color.BOLD}[+] ¡HASH ROTO CON ÉXITO!{Color.END}")
            for line in lines:
                if ':' in line:
                    parts = line.rsplit(':', 1)
                    print(f"{Color.WHITE}Hash: {parts[0]} -> {Color.GREEN}{Color.BOLD}{parts[1]}{Color.END}")

            send_notification("Hash Buster Pro", "¡Éxito! Hash encontrado.", is_success=True)
        else:
            print(f"{Color.RED}[-] No se encontró la contraseña en el diccionario.{Color.END}")
            send_notification("Hash Buster Pro", "Agotado: Sin resultados.", is_success=False)

        print(f"{Color.BLUE}{'='*60}{Color.END}\n")

    except KeyboardInterrupt:
        print(f"\n{Color.RED}[!] Proceso abortado por el usuario.{Color.END}")
        sys.exit(0)

# --- Main ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Hash Buster Pro", formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("input", help="Hash o archivo con hashes", nargs='?')
    parser.add_argument("wordlist", help="Diccionario (ej: rockyou.txt)", nargs='?')
    
    if len(sys.argv) == 1:
        print_banner()
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()
    print_banner()

    # Normalizar rutas
    raw_input = args.input
    target = ""
    is_file = False

    if raw_input:
        if os.path.isfile(raw_input):
            is_file = True
            target = os.path.abspath(raw_input)
        else:
            target = raw_input.strip()

    wordlist = args.wordlist
    if wordlist:
        wordlist = os.path.abspath(os.path.expanduser(wordlist))

    # Ejecutar según argumentos
    if target and not wordlist:
        identify_only(target, is_file)
    elif target and wordlist:
        if not os.path.isfile(wordlist):
            print(f"{Color.RED}[!] Diccionario no encontrado: {wordlist}{Color.END}")
            sys.exit(1)
        run_attack(target, wordlist, is_file)
