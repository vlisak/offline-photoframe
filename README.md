# Raspberry Pi Slideshow + Web Server

Řešení pro automatické přehrávání slideshow obrázků na Raspberry Pi s
paralelně běžícím webovým serverem (běží na hotspotu rPi pro nahrávání obrázků přes appku v telefonu - PWA redirect) a Python backendem.

## Ověřené prostředí

-   Raspberry Pi 4B (1 GB RAM)
-   Kapacitní displej Waveshare
-   Raspberry Pi OS
-   Python 3.x

## Hlavní funkce

-   Zobrazení slideshow na lokálním displeji
-   Webový server pro nahrávání obrázků přes PWA s redirectem na adresu webserveru na rPi hotspotu
-   Automatické spuštění po startu systému
-   Libovolné umístění projektu a skriptů (nutná konfigurace cest)

## Instalace

1.  Jednotlivé složky (až na PWA redirect - ten musí být na libovolném HTTPS webhostingu, ze kterého lze nainstalovat PWA) umísti do rPi

2.  Přesuň `desktop_entry_autostart` do autostartu:

## Konfigurace

### Python slideshow script (`slideshow_script.py`)

Nastav adresář s obrázky (uploads složka webserveru):

``` python
IMG_DIR = "/cesta/k/obrazkum"
```

### Bash script (`bash_script_for_autostart.sh`)

Nastav cestu k web serveru a slideshow scriptu:

``` bash
cd /cesta/k/web_serveru
python3 /cesta/k/slideshow_script.py
```

### Desktop entry (`.desktop`)

Umístění:

    /home/<user>/.config/autostart

Nastav v něm správnou cestu k Bash scriptu:

``` desktop
Exec=/cesta/k/bash_script_for_autostart.sh
```

## Pravidla při změně umístění

Pokud změníš adresáře nebo umístění skriptů, je nutné upravit: -
`IMG_DIR` v `slideshow_script.py` - `cd` a volání `python3` v
`bash_script_for_autostart.sh` - `Exec=` cestu v `.desktop` entry

## Obrázky pro slideshow

Ulož do adresáře definovaného v `IMG_DIR`.

### Doporučené formáty

-   `jpg`
-   `png`
-   `webp`

## Licence

MIT License -- volné použití i úpravy.

## Autor

`<Vaše jméno nebo GitHub profil>`{=html}
