import frappe
from frappe.model.naming import make_autoname

# ---------------------------------------------------------------------------
# Format der menschenlesbaren Ticket-ID
# ---------------------------------------------------------------------------
# Frappe-Platzhalter in make_autoname:
#   .YYYY. -> vierstelliges Jahr
#   .YY.   -> zweistelliges Jahr
#   .MM.   -> zweistelliger Monat
#   .##### -> fünfstelliger Counter, der pro distinktem Prefix in der Tabelle
#             `tabSeries` separat hochgezählt wird. Da das Prefix den Monat
#             enthält ("TCK-2026-04-"), resettet der Zähler automatisch zum
#             Monatswechsel auf 00001.
#
# Beispiele:
#   "TCK-.YYYY.-.MM.-.#####" -> TCK-2026-04-00001  (Default, monatlich)
#   "TCK-.YYYY.-.#####"      -> TCK-2026-00001     (jährlich)
#   "TCK-.#####"             -> TCK-00001          (nie reset)
TICKET_ID_PATTERN = "TCK-.YYYY.-.MM.-.#####"

# Marker, an dem wir erkennen, dass der Betreff bereits eine ID enthält
# (verhindert doppeltes Prefixing bei Mail-Replies des Kunden).
SUBJECT_TAG_PREFIX = "[TCK-"


def set_custom_ticket_id(doc, method=None):
    """
    before_insert-Hook für HD Ticket.

    - Vergibt eine neue menschenlesbare Ticket-ID, falls noch keine gesetzt ist.
    - Stellt diese ID als [TCK-YYYY-MM-#####] dem Betreff voran, damit sie
      automatisch in jeder ein- und ausgehenden E-Mail sichtbar ist.
    """

    # 1) ID nur einmal vergeben (idempotent, falls Hook mehrfach läuft)
    if not doc.get("custom_ticket_id"):
        doc.custom_ticket_id = make_autoname(TICKET_ID_PATTERN)

    # 2) Betreff mit ID prefixen, aber nur wenn noch kein [TCK-...] drin ist.
    #    So wird bei eingehenden Replies nichts doppelt gepackt.
    subject = (doc.get("subject") or "Neue Anfrage").strip()
    if SUBJECT_TAG_PREFIX not in subject:
        doc.subject = f"[{doc.custom_ticket_id}] {subject}"
