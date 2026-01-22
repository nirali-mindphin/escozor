from odoo import models, fields

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    order_source = fields.Selection([
        ('amazon', 'Amazon'),
        ('escozor', 'Escozor'),
        ('dealer', 'Dealer'),
    ], string="Order Source")

    order_number = fields.Char(string="Order Number")
    dealer_name = fields.Char(string="Dealer Name")

    customer_name = fields.Char(string="Customer Name")
    mobile = fields.Char(string="Mobile")
    city = fields.Char(string="City")

    installer_name = fields.Char(string="Installer Name")
    model_number = fields.Char(string="Model Number")

    purchase_date = fields.Date(string="Purchase Date")
    invoice_date = fields.Date(string="Invoice Date")
    invoice_number = fields.Char(string="Invoice Number")

    product_rating = fields.Selection(
        [(str(i), str(i)) for i in range(1, 6)],
        string="Product Rating"
    )

    installer_rating = fields.Selection(
        [(str(i), str(i)) for i in range(1, 6)],
        string="Installer Rating"
    )

    feedback = fields.Text(string="Feedback")

    lock_status = fields.Selection([
        ('done', 'Configuration Done'),
        ('pending', 'Configuration Pending')
    ], string="Lock Configuration Status")

    emergency_ack = fields.Boolean(string="Emergency Declaration")


class HelpdeskTeam(models.Model):
    _inherit = 'helpdesk.team'

    is_warranty_registration_team = fields.Boolean(
        string="Is Warranty Registration Team",
        help="Enable this if this team handles warranty registration tickets."
    )
