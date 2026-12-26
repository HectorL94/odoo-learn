from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestLibraryAccess(TransactionCase):
    """Chapter 4: internal users read the books, administrators manage them."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.book = cls.env['library.book'].create({'name': 'Test book', 'copies': 1})
        cls.reader = new_test_user(cls.env, 'library_reader', groups='base.group_user')
        cls.manager = new_test_user(cls.env, 'library_manager', groups='base.group_system')

    def test_reader_can_only_read(self):
        book = self.book.with_user(self.reader)
        self.assertEqual(book.name, 'Test book')
        for operation in ('create', 'write', 'unlink'):
            with self.subTest(operation=operation):
                self.assertFalse(book.has_access(operation))

    def test_reader_cannot_write(self):
        with self.assertRaises(AccessError):
            self.book.with_user(self.reader).write({'name': 'Changed'})

    def test_manager_has_full_access(self):
        book = self.book.with_user(self.manager)
        for operation in ('create', 'read', 'write', 'unlink'):
            with self.subTest(operation=operation):
                self.assertTrue(book.has_access(operation))
