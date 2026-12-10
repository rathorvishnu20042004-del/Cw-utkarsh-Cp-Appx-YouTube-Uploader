
import os
import sys
import subprocess
from app import app

bot = subprocess.Popen([sys.executable, "main.py"])

try:
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
finally:
    bot.terminate()
    bot.wait()
