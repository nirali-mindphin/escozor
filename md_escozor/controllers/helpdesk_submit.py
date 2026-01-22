from odoo import http
from odoo.http import request


class HelpdeskWebsiteController(http.Controller):

    @http.route(
        '/helpdesk/submit',
        type='http',
        auth='public',
        website=True,
        csrf=True
    )
    def submit_helpdesk_ticket(self, **post):
        """
        Create Helpdesk Ticket from Website (Odoo 17)
        """

        # ----------------------------
        # Basic required values
        # ----------------------------
        order_source = post.get('order_source')
        dealer_name = post.get('dealer_name')
        order_source = post.get('order_source')
        order_number = None

        if order_source == 'amazon':
            order_number = post.get('amazon_order_number')

        elif order_source == 'escozor':
            order_number = post.get('escozor_order_number')

        elif order_source == 'dealer':
            order_number = post.get('dealer_order_number')

        if order_source == 'amazon':
            ticket_name = f"Warranty | Amazon | {order_number}"

        elif order_source == 'escozor':
            ticket_name = f"Warranty | Escozor | {order_number}"

        elif order_source == 'dealer':
            dealer = dealer_name or 'Dealer'
            ticket_name = f"Warranty | Dealer | {dealer} | {order_number}"
        else:
            ticket_name = "Warranty Registration"

        team_id = post.get('team_id')
        team = request.env['helpdesk.team'].sudo().search(
            [('is_warranty_registration_team', '=', True)],
            limit=1
        )

        if not team_id:
            # Hard stop – team is required
            return request.render(
                'website.404'
            )

        # ----------------------------
        # Prepare ticket values
        # ----------------------------
        vals = {
            'name': ticket_name,
            'team_id': int(team.id if team.id else team_id),
            'partner_id': request.env.user.partner_id.id or False,
            'order_source': order_source,
            'order_number': order_number,
            'dealer_name': post.get('dealer_name'),
            'customer_name': post.get('customer_name'),
            'mobile': post.get('mobile'),
            'city': post.get('city'),
            'installer_name': post.get('installer_name'),
            'model_number': post.get('model_number'),
            'purchase_date': post.get('purchase_date') or False,
            'invoice_date': post.get('invoice_date') or False,
            'invoice_number': post.get('invoice_number'),
            'product_rating': post.get('product_rating'),
            'installer_rating': post.get('installer_rating'),
            'feedback': post.get('feedback'),
            'lock_status': post.get('lock_status'),
            'emergency_ack': bool(post.get('emergency_ack')),
        }

        # ----------------------------
        # Create ticket (sudo required)
        # ----------------------------
        ticket = request.env['helpdesk.ticket'].sudo().create(vals)

        # ----------------------------
        # Handle file uploads
        # ----------------------------
        def _create_attachment(field_name):
            file = post.get(field_name)
            if file:
                request.env['ir.attachment'].sudo().create({
                    'name': file.filename,
                    'type': 'binary',
                    'datas': file.read().encode('base64') if hasattr(file.read(), 'encode') else file.read(),
                    'res_model': 'helpdesk.ticket',
                    'res_id': ticket.id,
                })

        _create_attachment('invoice_file')
        _create_attachment('installed_lock_photo')

        # ----------------------------
        # Redirect to success page
        # ----------------------------
        return request.redirect('/your-ticket-has-been-submitted')
