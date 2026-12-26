# Cockpit

Statische Seite, die beim Öffnen aktuelle Kurse direkt bei Onvista abfragt. Als Ersatz dienen Kurse von Yahoo Finance. Ein GitHub-Ablauf holt diese werktags etwa alle 30 Minuten und veröffentlicht die Seite neu. Die übrigen Daten in `seite/daten.bin` sind verschlüsselt (AES-256-GCM).

Kartenumrisse und Ideen aus [ETFCockpit](https://github.com/planschkuh-bot/etfcockpit) (MIT-Lizenz), Diagramme mit [D3](https://d3js.org) (ISC-Lizenz).
