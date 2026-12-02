from pathlib import Path
import unittest
import re

ROOT = Path(__file__).resolve().parents[1]

class PortfolioStructureTests(unittest.TestCase):
    def test_required_files(self):
        for path in ('index.html','assets/css/site.css','assets/css/chatbot.css',
                     'assets/js/navigation.js','assets/js/chatbot.js'):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())

    def test_no_embedded_css_or_js(self):
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        self.assertNotRegex(html, r'<style(?:\s[^>]*)?>')
        self.assertNotRegex(html, r'<script\s*>')
        self.assertIn('href="assets/css/site.css"',html)
        self.assertIn('href="assets/css/chatbot.css"',html)
        self.assertIn('src="assets/js/navigation.js"',html)
        self.assertIn('src="assets/js/chatbot.js"',html)

    def test_script_order(self):
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        self.assertLess(html.index('assets/js/navigation.js'),html.index('assets/js/chatbot.js'))

    def test_chat_and_navigation_targets_present(self):
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        for name in ('menuDrawer','menuButton','menuBackdrop','cvchatPanel',
                     'cvchatToggle','cvchatMessages','cvchatForm','cvchatInput'):
            self.assertIn('id="'+name+'"',html)

if __name__ == '__main__':
    unittest.main()
