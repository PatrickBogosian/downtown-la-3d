"""Quick checks that run without a browser:  python -m unittest"""

import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

HERE = Path(__file__).parent


class CityTests(unittest.TestCase):
    def test_page_opens_without_errors(self):
        app = AppTest.from_file(str(HERE / "streamlit_app.py"), default_timeout=20).run()
        self.assertEqual([e.value for e in app.exception], [])

    def test_city_has_what_the_share_button_needs(self):
        city = (HERE / "city.html").read_text(encoding="utf-8")
        self.assertIn('class="card"', city)
        self.assertEqual(city.count("</body>"), 1)

    def test_city_matches_the_original(self):
        original = HERE.parent / "index.html"
        if not original.exists() or not (HERE.parent / "lib").exists():
            self.skipTest("Only checked on the computer where the city is made")
        self.assertEqual(original.read_bytes(), (HERE / "city.html").read_bytes(),
                         "Copy la3d/index.html over la3d/web/city.html")


if __name__ == "__main__":
    unittest.main()
