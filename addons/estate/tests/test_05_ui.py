from odoo import fields
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestEstateUi(TransactionCase):
    """Chapter 5: the menu opens the model, and the fields behave as expected."""

    def setUp(self):
        super().setUp()
        self.Model = self.env['estate.property']

    def _create(self, **values):
        return self.Model.create({'name': 'Test property', 'expected_price': 100000, **values})

    def test_action_and_menus(self):
        actions = self.env['ir.actions.act_window'].search([('res_model', '=', 'estate.property')])
        self.assertTrue(actions, "Create an ir.actions.act_window for estate.property")
        references = [f'ir.actions.act_window,{action.id}' for action in actions]
        menus = self.env['ir.ui.menu'].search([('action', 'in', references)])
        self.assertTrue(menus, "Create a menu linked to the action")
        self.assertTrue(menus[0].parent_id.parent_id, "The action menu must be on the third level")

    def test_default_values(self):
        record = self._create()
        self.assertEqual(record.bedrooms, 2)
        self.assertEqual(record.date_availability, fields.Date.add(fields.Date.today(), months=3))
        self.assertEqual(record.state, 'new')
        self.assertTrue(record.active)

    def test_selling_price_is_readonly(self):
        self.assertTrue(self.Model._fields['selling_price'].readonly)

    def test_fields_not_copied(self):
        record = self._create(selling_price=95000, date_availability='2020-01-01', state='sold')
        duplicate = record.copy()
        self.assertEqual(duplicate.selling_price, 0)
        self.assertNotEqual(duplicate.date_availability, record.date_availability)
        self.assertEqual(duplicate.state, 'new')

    def test_state(self):
        field = self.Model._fields['state']
        self.assertTrue(field.required)
        self.assertEqual(
            [key for key, _label in field.selection],
            ['new', 'offer_received', 'offer_accepted', 'sold', 'cancelled'],
        )

    def test_archived_record_is_hidden(self):
        record = self._create(active=False)
        self.assertNotIn(record, self.Model.search([]))
        self.assertIn(record, self.Model.with_context(active_test=False).search([]))
