from odoo import models,fields

class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Model for the books of the library"

    name = fields.Char(required = True, help = "Book title")
    isbn = fields.Char(index = True, string = "ISBN", help = "ISBN from a book")
    summary = fields.Text(help = "Summary of the book to explain what you are gonna to see inside")
    date_published = fields.Date(help = "Publication Date of the book")
    pages = fields.Integer(help = "Number of pages of the book")
    copies = fields.Integer(required = True, help = "Number of copies inside the magazine")
    replacement_cost = fields.Float(help = "Cost if the book is stolen/loosed")
    is_reference = fields.Boolean(help = "Este es un texto de ayuda")
    cover_type = fields.Selection(
        string = "Cover Type",
        selection = [
            ("hardcover","Hardcover"),
            ("paperback","Paperback"),
        ]
    )
    
    pass