from odoo import fields, models

class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = "Estate Property test by Hector"

    name = fields.Char(required=True, string="Title")
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date(string="Aviable From", copy=False, default=lambda self: fields.Date.add(fields.Date.today(), months=3))
    expected_price = fields.Float(required=True)
    selling_price = fields.Float(readonly=True, copy=False)
    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer(string="Living Area (sqm)")
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer(string="Garden Area (sqm)")
    garden_orientation = fields.Selection(
        string='Type',
        selection = [
            ("north","North"),
            ("south","South"),
            ("east","East"),
            ("west","West")
        ],
        help = "Orientacion en la que se encuentra el jardin"
    )
    active = fields.Boolean(default=True)
    state = fields.Selection(
        string= "State",
        required=True,
        copy=False,
        default='new',
        selection=[
            ('new','New'),
            ('offer_received','Offer Received'),
            ('offer_accepted','Offer Accepted'),
            ('sold','Sold'),
            ('cancelled','Cancelled')
        ]
    )