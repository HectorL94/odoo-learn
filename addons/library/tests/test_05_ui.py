from odoo import fields
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestLibraryUi(TransactionCase):
    """Chapter 5: the menu opens the model, and the fields behave as expected."""

    def setUp(self):
        super().setUp()
        self.Model = self.env['library.book']

    def test_action_and_menus(self):
        actions = self.env['ir.actions.act_window'].search([('res_model', '=', 'library.book')])
        self.assertTrue(actions, "Create an ir.actions.act_window for library.book")
        references = [f'ir.actions.act_window,{action.id}' for action in actions]
        menus = self.env['ir.ui.menu'].search([('action', 'in', references)])
        self.assertTrue(menus, "Create a menu linked to the action")
        self.assertTrue(menus[0].parent_id.parent_id, "The action menu must be on the third level")

    def test_default_values(self):
        book = self.Model.create({'name': 'Test book', 'copies': 1})
        self.assertEqual(book.date_acquired, fields.Date.today())
        self.assertEqual(book.condition, 'good')
        self.assertTrue(book.active)

    def test_fields_not_copied(self):
        book = self.Model.create({
            'name': 'Test book',
            'copies': 1,
            'isbn': '9788420412146',
            'date_acquired': '2020-01-01',
            'condition': 'worn',
        })
        duplicate = book.copy()
        self.assertFalse(duplicate.isbn)
        self.assertEqual(duplicate.date_acquired, fields.Date.today())
        self.assertEqual(duplicate.condition, 'good')

    def test_date_acquired_is_readonly(self):
        self.assertTrue(self.Model._fields['date_acquired'].readonly)
