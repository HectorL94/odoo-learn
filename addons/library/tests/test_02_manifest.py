import ast

from odoo.tests import TransactionCase, tagged
from odoo.tools import file_open


@tagged('post_install', '-at_install')
class TestManifest(TransactionCase):
    """Chapter 2: the module is installed, complete and shown as an app."""

    def setUp(self):
        super().setUp()
        self.module = self.env['ir.module.module'].search([('name', '=', 'library')])
        # Read the file itself: Odoo fills in the missing keys with default values.
        with file_open('library/__manifest__.py') as manifest_file:
            self.manifest = ast.literal_eval(manifest_file.read())

    def test_installed(self):
        self.assertEqual(self.module.state, 'installed')

    def test_expected_keys(self):
        for key in ('name', 'author', 'license'):
            with self.subTest(key=key):
                self.assertTrue(self.manifest.get(key), f"Add {key!r} to __manifest__.py")

    def test_depends_on_base(self):
        self.assertIn('base', self.manifest.get('depends', []))

    def test_is_an_app(self):
        self.assertTrue(self.module.application, "Add 'application': True to __manifest__.py")
