from odoo import models,fields

class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Model for the books of the library"

    name = fields.Char(required = True, help = "Book title")
    isbn = fields.Char(index = True, string = "ISBN", help = "ISBN from a book", copy = False)
    summary = fields.Text(help = "Summary of the book to explain what you are gonna to see inside")
    date_published = fields.Date(string='Published On', help = "Publication Date of the book")
    pages = fields.Integer(help = "Number of pages of the book")
    copies = fields.Integer(required = True, help = "Number of copies inside the magazine")
    replacement_cost = fields.Float(help = "Cost if the book is stolen/loosed")
    is_reference = fields.Boolean(
        string='Reference Only',
        help='Reference books can be read in the library but not borrowed.',
    )
    cover_type = fields.Selection(
        string = "Cover Type",
        selection = [
            ("hardcover","Hardcover"),
            ("paperback","Paperback"),
        ]
    )
    active = fields.Boolean(default=True)
    date_acquired = fields.Date(
        string="Acquired On",
        default=lambda self: fields.Date.add(fields.Date.today()),
        readonly = True,
        copy = False
    ) 
    condition = fields.Selection(
        required=True,
        copy = False,
        default = 'good',
        selection=[
            ('good','Good'),
            ('worn','Worn'),
            ('damaged','Damaged')
        ]
    )
    pass