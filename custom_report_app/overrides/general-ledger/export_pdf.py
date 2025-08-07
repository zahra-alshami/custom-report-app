import frappe
from frappe.utils.pdf import get_pdf
from frappe.utils.jinja import render_template
from frappe import _

def export_pdf(filters=None):
    from erpnext.accounts.report.general_ledger.general_ledger import execute

    # Run the actual report logic
    columns, data = execute(filters)

    # Prepare context for the template
    context = {
        "filters": filters,
        "columns": columns,
        "data": data,
        "report_title": _("General Ledger"),
    }

    # Use your custom HTML template
    html = render_template("custom_report_formats/templates/general_ledger_custom.html", context)

    # Return the PDF
    return get_pdf(html)
