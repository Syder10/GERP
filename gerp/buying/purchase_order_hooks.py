# GERP Buying Module — Purchase Order Hooks

import frappe
from frappe import _
from erpnext.buying.doctype.purchase_order.purchase_order import make_purchase_invoice

def on_submit(doc, method):
    """
    Custom logic when a Purchase Order is submitted.
    
    In our workflow, 'Submitted' implies the final approval by the Accounts department.
    Upon this approval, we automatically generate a Draft Purchase Invoice and 
    a Draft Payment Entry linked to it.
    """
    try:
        # 1. Create Purchase Invoice from Purchase Order
        pi = make_purchase_invoice(doc.name)
        # Inherit necessary fields or set defaults for PI if needed
        pi.set_posting_time = 1
        pi.insert()
        
        frappe.msgprint(_("Automatically created Draft Purchase Invoice: {0}").format(
            f"<a href='/app/purchase-invoice/{pi.name}'>{pi.name}</a>"
        ), alert=True)
        
        # 2. Create Payment Entry for the Purchase Invoice
        # We use the standard ERPNext helper to create a Payment Entry from a Purchase Invoice
        from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry
        pe = get_payment_entry("Purchase Invoice", pi.name, bank_account=None)
        pe.insert()
        
        frappe.msgprint(_("Automatically created Draft Payment Entry: {0}").format(
            f"<a href='/app/payment-entry/{pe.name}'>{pe.name}</a>"
        ), alert=True)

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "GERP Auto PI/PE Creation Failed")
        frappe.msgprint(_("Failed to auto-create Purchase Invoice or Payment Entry. You can create them manually."))

