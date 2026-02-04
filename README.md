# ⚡ HashBusterPro

---
### [ES] ESPAÑOL 🇪🇸
---

Hola Buenass. Les traigo **HashBusterPro**, una herramienta diseñada para automatizar el cracking de hashes con **Hashcat**. Olvídate de buscar manualmente qué tipo de hash tienes enfrente; esta herramienta lo identifica por longitud o prefijos y lanza el ataque optimizado al instante.

#### 🚀 ¿Qué hace esta herramienta?
1. **Identificación Automática:** Detecta MD5, NTLM, SHA-1, SHA-256, SHA-512 y hashes de sistema (Linux/Apache) con sal.
2. **Detección Inteligente:** Diferencia entre MD5 y NTLM analizando el uso de mayúsculas.
3. **Modo Silencioso:** Ejecuta Hashcat en segundo plano para mantener tu terminal limpia.
4. **Notificaciones Pro:** Te envía un aviso visual y reproduce un sonido cuando el hash ha sido roto.

#### 🛠️ Instalación y Uso
```bash
git clone [https://github.com/SecJoel/HashBusterPro.git](https://github.com/SecJoel/HashBusterPro.git)
cd HashBusterPro
chmod +x install.sh
sudo ./install.sh

# Solo identificar:
hashbuster <HASH_O_ARCHIVO>

# Identificar y Atacar:
hashbuster <HASH_O_ARCHIVO> /usr/share/wordlists/rockyou.txt

# ⚡ HashBusterPro

Heeey!. Here is **HashBusterPro**, a tool designed to automate hash cracking with **Hashcat**. I was tired of manually configuring attack modes and struggling with Hashcat syntax, so I automated the entire workflow into this script.

This tool is built to get straight to the point: you provide the hash, and it takes care of identification and cracking.

---

## 🚀 What does this tool do?

The workflow is designed to save you time during the identification phase:

1.  **Automatic Identification:** Detects MD5, NTLM, SHA-1, SHA-256, SHA-512, and system hashes (Linux/Apache) using salt ($).
2.  **Smart Detection:** It can distinguish between MD5 and NTLM (both 32 characters long) by analyzing if the hash contains uppercase letters.
3.  **Quiet Mode:** Runs Hashcat in the background, keeping your terminal clean and showing only the final result.
4.  **Notification System:** Sends a visual desktop notification and plays a system sound when the process finishes (success or failure).

---

## 🛠️ Quick Installation

I've included an installer so you don't have to run the script with `python3` every time. It sets it up as a native system command.

```bash
# Clone the repository
git clone [https://github.com/SecJoel/HashBusterPro.git](https://github.com/SecJoel/HashBusterPro.git)
cd HashBusterPro

# Give permissions and install
chmod +x install.sh
sudo ./install.sh
