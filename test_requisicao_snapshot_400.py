import requests
import time
import os
from datetime import datetime

# URL da câmera
url = "http://192.168.254.254/api/snapshot.cgi"

# Pasta de destino
output_dir = r"C:\TESTE_RX"

# Cria a pasta se não existir
os.makedirs(output_dir, exist_ok=True)

# Loop infinito para capturar imagens
while True:
    try:
        # Faz a requisição
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            # Nome do arquivo com timestamp
            filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".jpg"
            filepath = os.path.join(output_dir, filename)
            
            # Salva a imagem
            with open(filepath, "wb") as f:
                f.write(response.content)
            
            print(f"[OK] Imagem salva em: {filepath}")
        else:
            print(f"[ERRO] Status code {response.status_code}")
    
    except Exception as e:
        print(f"[ERRO] {e}")
    
    # Aguarda 1 segundo antes de capturar novamente
    time.sleep(1)
