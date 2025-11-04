# Requiere:
#   pip install cloudflare

from cloudflare import Cloudflare
import os

# ----------------------------
# CONFIGURACIÓN
# ----------------------------
api_token = "6NsN1_YrArWRM50hTt1uftcu_fhiOHZkzxQ1I_ul"  # Token DEMO
zone_id = "20d51b831dbb7b2a82ee78189f99d3a1"            # Zone ID destino

# ----------------------------
# RUTA DEL ARCHIVO A IMPORTAR
# ----------------------------
# Usaremos el archivo más reciente de la carpeta ~/Downloads/respaldo/
downloads_dir = os.path.join(os.path.expanduser("~"), "Downloads", "respaldo")

# Obtener el archivo más reciente
files = [os.path.join(downloads_dir, f) for f in os.listdir(downloads_dir) if f.endswith(".txt")]
if not files:
    raise SystemExit(f"No se encontró ningún archivo .txt en {downloads_dir}")

latest_file = max(files, key=os.path.getmtime)
print(f"Importando registros desde: {latest_file}")

# Leer contenido del archivo (formato BIND)
with open(latest_file, "r", encoding="utf-8") as f:
    bind_data = f.read()

# ----------------------------
# IMPORTACIÓN
# ----------------------------
client = Cloudflare(api_token=api_token)
response = client.dns.records.import_(zone_id=zone_id, file=bind_data)

# ----------------------------
# RESULTADO
# ----------------------------
print(f"Registros añadidos: {response.recs_added}")
print("Importación finalizada correctamente ✅")
