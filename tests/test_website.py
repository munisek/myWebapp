import unittest
import os
import re

class TestWebsite(unittest.TestCase):
    def setUp(self):
        # Assumes test is run from inside 'Website' directory or parent
        # Adjusting path to find index.html relative to this script
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.index_path = os.path.join(self.base_dir, 'index.html')
        self.css_path = os.path.join(self.base_dir, 'style.css')

    def test_files_exist(self):
        self.assertTrue(os.path.exists(self.index_path), "index.html not found")
        self.assertTrue(os.path.exists(self.css_path), "style.css not found")

    def test_index_content(self):
        with open(self.index_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Check for title
        self.assertIn('<title>', content, "Title tag missing")
        self.assertIn('Portfolio', content, "Title content might be incorrect")
        
        # Check for CSS link
        self.assertTrue(re.search(r'<link.*href="style.css".*>', content), "Link to style.css not found")
        
        # Check for important sections
        self.assertIn('id="about"', content)
        self.assertIn('id="academic"', content)
        self.assertIn('id="exams"', content)
        self.assertIn('id="skills"', content)
        self.assertIn('id="certifications"', content)

if __name__ == '__main__':
    unittest.main()
