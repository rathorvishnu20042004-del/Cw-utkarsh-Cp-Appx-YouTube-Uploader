
import os
import sys
import subprocess
import time
from app import app

bot = subprocess.Popen(
    [sys.executable, "-u", "main.py"],
    stdout=sys.stdout,
    stderr=sys.stdout
)

print("Telegram bot process started, PID:", bot.pid, flush=True)

try:
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
finally:
    bot.terminate()
    bot.wait()
