# GERP Shared Module — Notification Utilities
#
# Cross-department notification helpers that can be called from
# any GERP module or hooked into scheduler_events.

import frappe
from frappe import _


def send_daily_digest():
    """
    Scheduled task: sends a daily digest email to department heads.
    Wire this up in hooks.py under scheduler_events > cron.
    """
    pass


def notify_department(department, subject, message, doctype=None, docname=None):
    """
    Send a notification to all users in a specific department.

    Args:
        department (str): Department name (e.g. "Finance", "HR")
        subject (str): Notification subject
        message (str): Notification body (HTML supported)
        doctype (str, optional): Link to a specific doctype
        docname (str, optional): Link to a specific document
    """
    users = frappe.get_all(
        "Employee",
        filters={"department": department, "status": "Active"},
        pluck="user_id",
    )

    for user in users:
        if user:
            frappe.publish_realtime(
                event="msgprint",
                message=message,
                user=user,
            )


def notify_all_departments(subject, message, doctype=None, docname=None):
    """
    Broadcast a notification to all active employees across all departments.
    Use sparingly — for company-wide announcements only.
    """
    users = frappe.get_all(
        "Employee",
        filters={"status": "Active"},
        pluck="user_id",
    )

    for user in users:
        if user:
            frappe.publish_realtime(
                event="msgprint",
                message=message,
                user=user,
            )
