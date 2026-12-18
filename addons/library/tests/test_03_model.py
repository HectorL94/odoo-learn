from psycopg2.errors import NotNullViolation

from odoo.tests import TransactionCase, tagged
from odoo.tools import mute_logger

EXPECTED_TYPES = {
    'name': 'char',
    'isbn': 'char',
    'summary': 'text',
    'date_published': 'date',
    'pages': 'integer',
    'copies': 'integer',
    'replacement_cost': 'float',
    'is_reference': 'boolean',
    'cover_type': 'selection',
}


@tagged('post_install', '-at_install')
class TestLibraryBook(TransactionCase):
    """Chapter 3: the model exists and its fields have the right type."""

    def setUp(self):
        super().setUp()
        self.assertIn('library.book', self.env, "Model not loaded: check _name and the __init__.py files")
        self.Model = self.env['library.book']

    def test_description(self):
        self.assertNotEqual(self.Model._description, self.Model._name, "Add a _description")

    def test_field_types(self):
        for name, expected_type in EXPECTED_TYPES.items():
            with self.subTest(field=name):
                self.assertIn(name, self.Model._fields, f"Field {name!r} is missing")
                self.assertEqual(self.Model._fields[name].type, expected_type)

    def test_selection_values(self):
        keys = {key for key, _label in self.Model._fields['cover_type'].selection}
        self.assertEqual(keys, {'hardcover', 'paperback'})

    @mute_logger('odoo.sql_db')
    def test_required_fields(self):
        valid = {'name': 'Test book', 'copies': 1}
        self.assertTrue(self.Model.create(valid))
        for name in valid:
            values = {key: value for key, value in valid.items() if key != name}
            with self.subTest(field=name), self.assertRaises(NotNullViolation), self.cr.savepoint():
                self.Model.create(values)
