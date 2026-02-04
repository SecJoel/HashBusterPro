#!/bin/bash

# Colores para el instalador
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}[*] Instalando HashBusterPro...${NC}"

# Verificar si es root
if [ "$EUID" -ne 0 ]; then 
  echo -e "${RED}[!] Por favor, ejecuta el instalador como sudo${NC}"
  exit
fi

# Dar permisos al script de python
chmod +x hash_buster.py

# Mover al path del sistema
cp hash_buster.py /usr/local/bin/hashbuster

# Verificar dependencias
echo -e "${BLUE}[*] Verificando dependencias...${NC}"
if ! command -v hashcat &> /dev/null; then
    echo -e "${RED}[!] Hashcat no está instalado. Instalando...${NC}"
    apt-get update && apt-get install -y hashcat notify-send
else
    echo -e "${GREEN}[+] Hashcat ya está presente.${NC}"
fi

echo -e "${GREEN}[+] Instalación completada con éxito.${NC}"
echo -e "${BLUE}[i] Ahora puedes usar la herramienta escribiendo: ${NC}hashbuster"
