app_name = "helpdesk_custom_id"
app_title = "Helpdesk Custom Ticket ID"
app_publisher = "Your Name"
app_description = "Human-readable Ticket IDs (TCK-YYYY-MM-#####) für Frappe Helpdesk"
app_email = "you@example.com"
app_license = "MIT"
required_apps = ["helpdesk"]

# ---------------------------------------------------------------------------
# Installation / Migration
# ---------------------------------------------------------------------------
# after_install läuft einmal bei `bench install-app`.
# after_migrate läuft bei jedem `bench migrate` und sorgt dafür, dass das
# Custom Field auch nach Updates/DB-Restores garantiert vorhanden ist.
after_install = "helpdesk_custom_id.install.after_install"
after_migrate = "helpdesk_custom_id.install.after_install"

# ---------------------------------------------------------------------------
# Document Events
# ---------------------------------------------------------------------------
doc_events = {
    "HD Ticket": {
        "before_insert": "helpdesk_custom_id.overrides.ticket.set_custom_ticket_id",
    }
}
