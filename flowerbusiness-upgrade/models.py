"""Persistent catalog and manager settings; legacy JSON order compatibility."""
import json
import os
import secrets
import sqlite3
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from threading import RLock

DATA_DIR = Path(os.environ.get('FLOWER_DATA_DIR', Path(__file__).resolve().parent / 'data'))
DATA_FILE = Path(os.environ.get('TEAM_DATA_FILE', DATA_DIR / 'entries.json'))
DB = DATA_DIR / 'shop.sqlite3'
LOCK = RLock()

@contextmanager
def connect():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB, timeout=10)
    db.row_factory = sqlite3.Row
    try:
        with db:
            yield db
    finally:
        db.close()

def init():
    with connect() as db:
        db.execute('CREATE TABLE IF NOT EXISTS flowers (id INTEGER PRIMARY KEY, name TEXT NOT NULL COLLATE NOCASE UNIQUE, species TEXT NOT NULL, description TEXT NOT NULL, price_cents INTEGER NOT NULL CHECK(price_cents > 0), active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)))')
        db.execute('CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
        seeded = db.execute("SELECT 1 FROM settings WHERE key='seeded'").fetchone()
        if not seeded:
            db.executemany('INSERT OR IGNORE INTO flowers(name,species,description,price_cents) VALUES(?,?,?,?)', [
                ('Blue Java Orchid','Thalassia orchid','A stunning variant featuring vibrant blue petals, grown under specialized greenhouse conditions.',6500),
                ('Crimson Pitcher Plant','Nepenthes rajah','A striking pitcher plant with rich crimson tones and an unusual form.',8500),
                ('Golden Bird of Paradise','Strelitzia reginae','A dramatic tropical flower with golden-orange blooms.',5000)])
            db.execute("INSERT INTO settings VALUES('seeded','1')")
        db.execute('INSERT OR IGNORE INTO settings VALUES(?,?)', ('secret_key',secrets.token_hex(32)))

def setting(key):
    with connect() as db:
        row = db.execute('SELECT value FROM settings WHERE key=?',(key,)).fetchone()
        return row['value'] if row else None

def set_setting(key,value):
    with connect() as db:
        db.execute('INSERT INTO settings VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value',(key,value))

def flowers(active_only=True):
    with connect() as db:
        return [dict(row) for row in db.execute('SELECT * FROM flowers' + (' WHERE active=1' if active_only else '') + ' ORDER BY id')]

def flower(id,active_only=True):
    with connect() as db:
        row = db.execute('SELECT * FROM flowers WHERE id=?' + (' AND active=1' if active_only else ''),(id,)).fetchone()
        return dict(row) if row else None

def add_flower(name,species,description,price_cents):
    with connect() as db:
        return db.execute('INSERT INTO flowers(name,species,description,price_cents) VALUES(?,?,?,?)',(name,species,description,price_cents)).lastrowid

def set_active(id,active):
    with connect() as db:
        return db.execute('UPDATE flowers SET active=? WHERE id=?',(int(active),id)).rowcount

def get_entries():
    with LOCK:
        if not DATA_FILE.exists(): return []
        with DATA_FILE.open(encoding='utf-8') as f: return json.load(f)

def save_entry(entry):
    with LOCK:
        entries=get_entries()
        entry['submitted']=datetime.now(timezone.utc).isoformat(timespec='seconds')
        entries.append(entry)
        DATA_FILE.parent.mkdir(parents=True,exist_ok=True)
        temp=None
        try:
            with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=DATA_FILE.parent,delete=False) as f:
                temp=f.name
                json.dump(entries,f,indent=2)
            os.replace(temp,DATA_FILE)
        finally:
            if temp and os.path.exists(temp): os.unlink(temp)
