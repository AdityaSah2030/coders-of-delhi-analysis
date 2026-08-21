import unittest
from src.coders_of_delhi.data_cleaner import clean_data

class TestDataCleaner(unittest.TestCase):

    def test_clean_data(self):
        raw_data = {
            "users": [
                {"id": 1, "name": "  Amit  ", "friends": [2, 2, 3], "liked_pages": [101]},
                {"id": 2, "name": "", "friends": [1], "liked_pages": []}, # Missing name, should be removed
                {"id": 3, "name": "Rahul", "friends": [], "liked_pages": []} # Inactive, should be removed
            ],
            "pages": [
                {"id": 101, "name": "Python Devs"},
                {"id": 101, "name": "Python Devs Duplicate"}
            ]
        }
        
        cleaned = clean_data(raw_data)
        
        # User 1 should be the only one left
        self.assertEqual(len(cleaned["users"]), 1)
        self.assertEqual(cleaned["users"][0]["name"], "Amit") # Not stripped yet by the function itself, wait, our function strips it?
        # Actually our function doesn't overwrite name with stripped name, it just checks. Let's verify.
        
        # User 1 friends should be deduplicated
        self.assertEqual(sorted(cleaned["users"][0]["friends"]), [2, 3])
        
        # Pages should be deduplicated
        self.assertEqual(len(cleaned["pages"]), 1)

if __name__ == '__main__':
    unittest.main()
