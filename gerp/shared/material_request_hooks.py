# GERP Shared Module — Material Request Hooks

import frappe
from frappe import _
from erpnext.stock.doctype.material_request.material_request import make_purchase_order

def before_save(doc, method):
    """
    Custom logic for Material Request before saving.
    
    If the document is new and being saved as a Draft, we check if the user
    is a 'Department Manager'. If they are, we automatically advance the
    workflow state to 'Pending Procurement Approval', skipping the Dept Head.
    """
    # Assuming the workflow states are named exactly like this
    if doc.is_new() and not doc.workflow_state:
        # Check if the current user has the 'Department Manager' role
        if "Department Manager" in frappe.get_roles(frappe.session.user):
            doc.workflow_state = "Pending Procurement Approval"
        else:
            doc.workflow_state = "Pending Dept Head Approval"


def on_submit(doc, method):
    """
    Custom logic when a Material Request is submitted.
    
    In our workflow, 'Submitted' implies Procurement has approved it.
    If it's a Purchase request, we automatically generate a Draft Purchase Order.
    """
    if doc.material_request_type == 'Purchase':
        try:
            # make_purchase_order returns a mapped PO document (not saved yet)
            po = make_purchase_order(doc.name)
            
            # Save the new PO to the database as a Draft
            po.insert()
            
            # Notify the user
            frappe.msgprint(_("Automatically created Draft Purchase Order: {0}").format(
                f"<a href='/app/purchase-order/{po.name}'>{po.name}</a>"
            ), alert=True)
            
        except Exception as e:
            frappe.log_error(frappe.get_traceback(), "GERP Auto PO Creation Failed")
            frappe.msgprint(_("Failed to auto-create Purchase Order. You can create it manually from the 'Create' menu."))


def on_cancel(doc, method):
    pass
