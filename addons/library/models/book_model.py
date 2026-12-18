from odoo import models,fields

class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Model for the books of the library"

    name = fields.Text(required = True, string = "Book title")
    isbn = fields.Char(index = True, string = "ISBN from a book")
    summary = fields.Text(string = "Summary of the book to explain what you are gonna to see inside")
    date_published = fields.Date(string = "Publication Date of the book")
    pages = fields.Integer(string = "Number of pages of the book")
    copies = fields.Integer(required = True, string = "Number of copies inside the magazine")
    replacement_cost = fields.Float(required = True, string = "Cost if the book is stolen/loosed")
    is_reference = fields.Boolean(required = True, string= "If it can be consulted only on the library", help = "Este es un texto de ayuda")
    cover_type = fields.Selection(
        string = "If the book is Hardcover or Paperback",
        selection = [
            ("hardcover","Hardcover"),
            ("paperback","Paperback"),
        ]
    )
    
    pass