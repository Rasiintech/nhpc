import frappe

no_cache = 1  # optional, but good for protected pages

# def get_context(context):
#     # If user is not logged in, redirect to login page
#     if frappe.session.user == "Guest":
#         # after login, send them back to /nhpc
#         # frappe.local.flags.redirect_location = "/login?redirect-to=/nhpc"
#         # frappe.local.flags.redirect_location = "/login?redirect-to=/nhpc_app_from"
#         raise frappe.Redirect

#     # (optional) add extra context variables for your template
#     context.title = "NHPC"
#     return context
