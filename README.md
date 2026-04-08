# Helpdesk Custom Ticket ID

Kleine Frappe-App für **Frappe Helpdesk / ERPNext v16**, die:

1. ein zusätzliches Feld `custom_ticket_id` auf `HD Ticket` anlegt,
2. bei jedem neuen Ticket automatisch eine menschenlesbare ID im Format
   `TCK-YYYY-MM-#####` vergibt (Zähler resettet monatlich),
3. diese ID dem Ticket-`subject` voranstellt, sodass sie automatisch in
   jeder Acknowledgement-Mail und jeder Agent-Antwort auftaucht.

Der interne Primärschlüssel (`HD Ticket.name`) bleibt unangetastet auf
`autoincrement`, es gibt also keinerlei Risiko für bestehende Relationen,
URLs oder E-Mail-Threading.

## Installation

```bash
cd ~/frappe-bench

# Zip entpacken und nach apps/ verschieben
unzip helpdesk_custom_id.zip
mv helpdesk_custom_id apps/

# Python-Dependencies registrieren
./env/bin/pip install -e apps/helpdesk_custom_id

# Auf der Zielsite installieren
bench --site deine-site.local install-app helpdesk_custom_id
bench --site deine-site.local migrate
bench restart
```

## Format ändern

Das Format ist in `helpdesk_custom_id/overrides/ticket.py` als Konstante
`TICKET_ID_PATTERN` hinterlegt. Beispiele:

- `TCK-.YYYY.-.MM.-.#####` → `TCK-2026-04-00001` (monatlich, Default)
- `TCK-.YYYY.-.#####`      → `TCK-2026-00001`    (jährlich)
- `TCK-.#####`             → `TCK-00001`         (nie reset)

Nach einer Änderung: `bench restart`.

## Deinstallation

```bash
bench --site deine-site.local uninstall-app helpdesk_custom_id
```

Das Custom Field `custom_ticket_id` wird dabei automatisch entfernt.

## Lizenz

MIT
