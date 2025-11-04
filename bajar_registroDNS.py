#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Requiere:
#   pip install cloudflare

from cloudflare import Cloudflare
import os
import datetime

# ----------------------------
# CONFIGURACIÓN
# ----------------------------
api_token = "6NsN1_YrArWRM50hTt1uftcu_fhiOHZkzxQ1I_ul"  # Token DEMO
zone_id = "20d51b831dbb7b2a82ee78189f99d3a1"            # Reemplaza con tu zone_id real

# ----------------------------
# EXPORTACIÓN
# ----------------------------
client = Cloudflare(api_token=api_token)
response = client.dns.records.export(zone_id=zone_id)

# ----------------------------
# GUARDAR ARCHIVO
# ----------------------------
# Carpeta destino: Descargas/respaldo
downloads_dir = os.path.join(os.path.expanduser("~"), "Downloads", "respaldo")
os.makedirs(downloads_dir, exist_ok=True)

# Nombre del archivo con timestamp
timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
file_path = os.path.join(downloads_dir, f"bind_export_{timestamp}.txt")

# Guardar el contenido (BIND zone file)
with open(file_path, "w", encoding="utf-8") as f:
    f.write(response)

print(f"Zona exportada correctamente → {file_path}")
