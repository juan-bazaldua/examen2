import os
import subprocess

root = "mi_proyecto"
os.makedirs(root, exist_ok=True)

folders = ["src", "docs", "tests", "config"]
files = ["README.md", "main.py", "config.json"]

for f in folders:
    os.makedirs(os.path.join(root, f), exist_ok=True)

for file in files:
    open(os.path.join(root, file), "w").close()

# Inicializar Git
subprocess.run(["git", "init", root])
subprocess.run(["git", "-C", root, "add", "."])
subprocess.run(["git", "-C", root, "commit", "-m", "primer commit"])

print("Proyecto creado y commit hecho. Ya no verás 'U'.")
