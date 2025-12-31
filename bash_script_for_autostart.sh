#!/bin/bash
# Spustit hotspot při startu
create_ap --hidden wlan0 wifi_name wifi_password &
# Spustit webový server
cd web_server_path
php -S 0.0.0.0:8000 -d upload_max_filesize=50M -d post_max_size=60M -d memory_limit=128M &
# Chvilku pauza at se stihne nacist GUI
sleep 3
# Spustit slideshow
python3 slideshow_skript_path
