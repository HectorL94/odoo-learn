from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestEstateAccess(TransactionCase):
    """Chapter 4: internal users manage properties, portal users see nothing."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.property = cls.env['estate.property'].create({
            'name': 'Test property',
            'expected_price': 100000,
        })
        cls.internal_user = new_test_user(cls.env, 'estate_internal', groups='base.group_user')
        cls.portal_user = new_test_user(cls.env, 'estate_portal', groups='base.group_portal')

    def test_internal_user_has_full_access(self):
        record = self.property.with_user(self.internal_user)
        for operation in ('create', 'read', 'write', 'unlink'):
            with self.subTest(operation=operation):
                self.assertTrue(record.has_access(operation))

    def test_portal_user_is_rejected(self):
        with self.assertRaises(AccessError):
            self.property.with_user(self.portal_user).read(['name'])
