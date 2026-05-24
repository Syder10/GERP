app_name = "gerp"
app_title = "GERP"
app_publisher = "GERP Team"
app_description = "Custom ERP application built on Frappe/ERPNext"
app_email = "admin@gerp.com"
app_license = "MIT"
app_icon = "fa fa-building"
app_color = "#2c3e50"

# Required apps — GERP extends both ERPNext and HRMS
required_apps = ["frappe", "erpnext", "hrms"]

# Development version
develop_version = "0.0.1"

# --------------------------------------------------------------------------
# App Assets (JS/CSS bundles included on every page)
# --------------------------------------------------------------------------
# --------------------------------------------------------------------------
# UI Injectors
# --------------------------------------------------------------------------
# Includes in <head>
app_include_css = "/assets/gerp/css/gerp.css"
app_include_js = "/assets/gerp/js/gerp.js"

# --------------------------------------------------------------------------
# Page / Doctype Javascript
# --------------------------------------------------------------------------
doctype_list_js = {
    "Material Request": "public/js/material_request_list.js"
}

# include js, css files in header of desk.html
# app_include_css = "/assets/gerp/css/gerp.css"
# app_include_js = "/assets/gerp/js/gerp.js"

# --------------------------------------------------------------------------
# Website / Portal
# --------------------------------------------------------------------------
# website_route_rules = []
# web_include_js = "/assets/gerp/js/gerp-web.js"
# web_include_css = "/assets/gerp/css/gerp-web.css"

# --------------------------------------------------------------------------
# DocType JavaScript overrides
# --------------------------------------------------------------------------
# Use this to inject custom JS into standard ERPNext/HRMS doctypes
# Example: doctype_js = {"Material Request": "public/js/material_request.js"}
# doctype_js = {}
# doctype_list_js = {}
# doctype_tree_js = {}
# doctype_calendar_js = {}

# --------------------------------------------------------------------------
# Fixtures
# --------------------------------------------------------------------------
# Export specific records for deployment across sites
# fixtures = [
#     {"dt": "Custom Field", "filters": [["module", "=", "GERP"]]},
#     {"dt": "Property Setter", "filters": [["module", "=", "GERP"]]},
#     {"dt": "Workflow"},
#     {"dt": "Workflow State"},
#     {"dt": "Workflow Action Master"},
# ]

# --------------------------------------------------------------------------
# Document Events
# --------------------------------------------------------------------------
# Hook into standard ERPNext/HRMS document lifecycle events
doc_events = {
    "Material Request": {
        "before_save": "gerp.shared.material_request_hooks.before_save",
        "on_submit": "gerp.shared.material_request_hooks.on_submit",
        "on_cancel": "gerp.shared.material_request_hooks.on_cancel",
    },
    "Purchase Order": {
        "on_submit": "gerp.buying.purchase_order_hooks.on_submit",
    },
}

# --------------------------------------------------------------------------
# Scheduled Tasks
# --------------------------------------------------------------------------
# scheduler_events = {
#     "hourly": [],
#     "daily": [],
#     "weekly": [],
#     "monthly": [],
#     "cron": {
#         "0 9 * * *": [
#             "gerp.shared.notifications.send_daily_digest",
#         ],
#     },
# }

# --------------------------------------------------------------------------
# Permissions / Override Methods
# --------------------------------------------------------------------------
# override_whitelisted_methods = {}
# has_permission = {}
# permission_query_conditions = {}

# --------------------------------------------------------------------------
# Custom Jinja methods & filters
# --------------------------------------------------------------------------
# jinja = {
#     "methods": [],
#     "filters": [],
# }

# --------------------------------------------------------------------------
# Boot Session — data loaded on every page load
# --------------------------------------------------------------------------
# boot_session = "gerp.startup.boot.boot_session"

# --------------------------------------------------------------------------
# After Install / After Migrate hooks
# --------------------------------------------------------------------------
# after_install = "gerp.setup.install.after_install"
# after_migrate = "gerp.setup.install.after_migrate"

# --------------------------------------------------------------------------
# SHARED MODULE NOTES
# --------------------------------------------------------------------------
# The "Shared" module (gerp/shared/) contains cross-department resources:
#   - Material Request customizations (hooks, custom fields, workflows)
#   - Notification templates shared across all departments
#   - Email templates and utilities
#
# Material Request is an existing ERPNext doctype (erpnext.stock.doctype.material_request).
# We customize it via doc_events, custom fields, and property setters rather than
# re-creating it, so all departments can use it from a unified workspace.
# --------------------------------------------------------------------------
