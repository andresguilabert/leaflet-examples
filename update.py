from pathlib import Path
import subprocess
base_dir = Path(__file__).resolve().parent

archivos_html = list(base_dir.glob("*.html"))
ruta = "https://andresguilabert.github.io/leaflet-examples/"

contenido = [(item.name, ruta + item.name) for item in archivos_html]

txt = "\n".join(f'<a href="{ruta}" target="_blank">{nombre}</a><br>' for nombre, ruta in contenido)

html=f"""
<html>
<body>
<pre>
{txt}
</pre>
</body>
</html>
"""

output = base_dir / "index.html"
output.write_text(html, encoding = "utf-8")


subprocess.run(["git", "add", "."], cwd=base_dir, check=True)

subprocess.run(["git", "commit", "-m", "Update repository"], cwd=base_dir, check=True)

subprocess.run(["git", "push"], cwd=base_dir, check=True)