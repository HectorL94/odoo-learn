from psycopg2.errors import NotNullViolation

from odoo.tests import TransactionCase, tagged
from odoo.tools import mute_logger

EXPECTED_TYPES = {
    'name': 'char',
    'description': 'text',
    'postcode': 'char',
    'date_availability': 'date',
    'expected_price': 'float',
    'selling_price': 'float',
    'bedrooms': 'integer',
    'living_area': 'integer',
    'facades': 'integer',
    'garage': 'boolean',
    'garden': 'boolean',
    'garden_area': 'integer',
    'garden_orientation': 'selection',
}


@tagged('post_install', '-at_install')
class TestEstateProperty(TransactionCase):
    """Chapter 3: the model exists and its fields have the right type."""

    def setUp(self):
        super().setUp()
        self.assertIn('estate.property', self.env, "Model not loaded: check _name and the __init__.py files")
        self.Model = self.env['estate.property']

    def test_description(self):
        self.assertNotEqual(self.Model._description, self.Model._name, "Add a _description")

    def test_field_types(self):
        for name, expected_type in EXPECTED_TYPES.items():
            with self.subTest(field=name):
                self.assertIn(name, self.Model._fields, f"Field {name!r} is missing")
                self.assertEqual(self.Model._fields[name].type, expected_type)

    def test_selection_values(self):
        keys = {key for key, _label in self.Model._fields['garden_orientation'].selection}
        self.assertEqual(keys, {'north', 'south', 'east', 'west'})

    @mute_logger('odoo.sql_db')
    def test_required_fields(self):
        valid = {'name': 'Test property', 'expected_price': 100000}
        self.assertTrue(self.Model.create(valid))
        for name in valid:
            values = {key: value for key, value in valid.items() if key != name}
            with self.subTest(field=name), self.assertRaises(NotNullViolation), self.cr.savepoint():
                self.Model.create(values)
