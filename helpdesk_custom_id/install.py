import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field


def after_install():
    """Idempotent: legt das Custom Field an, falls es noch nicht existiert."""
    create_custom_field(
        "HD Ticket",
        {
            "fieldname": "custom_ticket_id",
            "label": "Ticket ID",
            "fieldtype": "Data",
            "insert_after": "subject",
            "read_only": 1,
            "in_list_view": 1,
            "in_standard_filter": 1,
            "unique": 1,
            "no_copy": 1,
            "translatable": 0,
            "description": "Menschenlesbare Ticket-ID, automatisch vergeben im Format TCK-YYYY-MM-#####",
        },
    )
    frappe.db.commit()
