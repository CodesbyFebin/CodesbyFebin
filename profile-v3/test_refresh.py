import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
import refresh

class ProfileTests(unittest.TestCase):
    def test_all_assets_parse(self):
        for path in Path(__file__).parent.rglob("*.svg"):
            self.assertEqual(ET.parse(path).getroot().tag,"{http://www.w3.org/2000/svg}svg")
    def test_skyline_zero_and_positive(self):
        for n in (0, 3):
            calendar={"totalContributions":n,"weeks":[{"contributionDays":[{"contributionCount":n,"date":"2026-01-01","weekday":4}]}]}
            for theme in refresh.THEMES:
                result=refresh.skyline(theme,calendar,"unit test")
                ET.fromstring(result)
                self.assertIn(f"2026-01-01: {n} contributions",result)
    def test_invalid_calendars(self):
        with self.assertRaises(ValueError):
            refresh.skyline("dark",{"weeks":[]},"unit test")
    def test_linked_local_assets(self):
        import re
        root=Path(__file__).parent.parent
        readme=(root/"README.md").read_text()
        for link in re.findall(r'(?:src|srcset)="(profile-v3/[^"]+)"',readme):
            self.assertTrue((root/link).is_file(),link)
        self.assertEqual(readme.count("<!-- DEV:START -->"),1)
        self.assertEqual(readme.count("<!-- DEV:END -->"),1)

if __name__=="__main__": unittest.main()
