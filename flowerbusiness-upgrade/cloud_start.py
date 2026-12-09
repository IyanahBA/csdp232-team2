"""Production startup: initialize persistent storage and launch a single worker."""
import os
import sys
from pathlib import Path

mount = os.environ.get('RAILWAY_VOLUME_MOUNT_PATH')
if not mount or not Path(mount).is_dir():
    sys.exit('Attach a Railway persistent volume at /data before starting.')
os.environ['FLOWER_DATA_DIR'] = mount
os.environ['TEAM_DATA_FILE'] = str(Path(mount) / 'entries.json')
os.environ['FLOWER_HTTPS'] = '1'
import models
from werkzeug.security import generate_password_hash
models.init()
if not models.setting('manager_password'):
    password = os.environ.get('FLOWER_MANAGER_PASSWORD', '')
    if not 12 <= len(password) <= 256:
        sys.exit('Set FLOWER_MANAGER_PASSWORD securely in Railway Variables (12–256 characters).')
    models.set_setting('manager_password', generate_password_hash(password))
os.environ.pop('FLOWER_MANAGER_PASSWORD', None)
port = os.environ.get('PORT', '8080')
os.execvp('gunicorn', ['gunicorn', '--bind', f'0.0.0.0:{port}', '--workers', '1', '--threads', '4', '--timeout', '30', 'app:app'])
