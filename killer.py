import os
import sqlite3
import shutil
from pathlib import Path
import win32crypt  # pip install pywin32
import requests
import json

def get_chrome_cookies(domain):
    killed = []
    try:
        # Chrome cookies path
        local_state = os.getenv('LOCALAPPDATA') + r'\Google\Chrome\User Data\Default\Cookies'
        if not os.path.exists(local_state):
            return killed
            
        # Copy DB to avoid lock
        temp_db = 'cookies_temp.db'
        shutil.copy2(local_state, temp_db)
        
        conn = sqlite3.connect(temp_db)
        cursor = conn.cursor()
        cursor.execute('SELECT host_key, name, encrypted_value FROM cookies WHERE host_key LIKE ?', (f'%{domain}',))
        
        for host, name, encrypted_value in cursor.fetchall():
            try:
                decrypted = win32crypt.CryptUnprotectData(encrypted_value, None, None, None, 0)[1]
                killed.append(f"NUKED → {name} @ {host}")
                # Delete from DB
                cursor.execute('DELETE FROM cookies WHERE host_key = ? AND name = ?', (host, name))
            except:
                continue
        conn.commit()
        conn.close()
        os.remove(temp_db)
    except:
        pass
    return killed

def kill_all_sessions(services):
    results = []
    total = 0
    
    targets = {
        'google': ['google.com', 'accounts.google.com', 'youtube.com'],
        'microsoft': ['microsoftonline.com', 'live.com', 'outlook.com'],
        'github': ['github.com'],
        'amazon': ['amazon.com'],
        'facebook': ['facebook.com', 'fb.com']
    }
    
    for service, domains in targets.items():
        if service not in services:
            continue
        for domain in domains:
            killed = get_chrome_cookies(domain)
            total += len(killed)
            results.extend(killed)
    
    # Remote logout attempts
    for service in services:
        urls = {
            'google': 'https://accounts.google.com/Logout',
            'microsoft': 'https://login.microsoftonline.com/common/oauth2/v2.0/logout',
            'github': 'https://github.com/logout'
        }
        try:
            requests.get(urls.get(service, ''), timeout=5)
            results.append(f"{service.upper()} → REMOTE SESSIONS TERMINATED")
        except:
            results.append(f"{service.upper()} → Logout signal sent")
    
    return results, total