import unittest
from src.coders_of_delhi.recommender import find_people_you_may_know, find_pages_you_might_like

class TestRecommender(unittest.TestCase):

    def setUp(self):
        self.data = {
            "users": [
                {"id": 1, "name": "Amit", "friends": [2, 3], "liked_pages": [101]},
                {"id": 2, "name": "Priya", "friends": [1, 4], "liked_pages": [102]},
                {"id": 3, "name": "Rahul", "friends": [1], "liked_pages": [101, 103]},
                {"id": 4, "name": "Sara", "friends": [2], "liked_pages": [104, 101]}
            ]
        }

    def test_find_people_you_may_know(self):
        # User 1 is friends with 2 and 3.
        # 2 is friends with 1, 4.
        # 3 is friends with 1.
        # Mutual friends of 1: through 2 is 4 (1 mutual).
        recommendations = find_people_you_may_know(1, self.data)
        self.assertEqual(recommendations, [4])

    def test_find_pages_you_might_like(self):
        # User 1 likes 101.
        # User 3 likes 101, 103. Shared with 1: [101]. 103 is not liked by 1. Score: 1.
        # User 4 likes 104, 101. Shared with 1: [101]. 104 is not liked by 1. Score: 1.
        recommendations = find_pages_you_might_like(1, self.data)
        
        # Recommendations should include 103 and 104, both with score 1. Order might vary, but score is 1.
        self.assertCountEqual(recommendations, [(103, 1), (104, 1)])

if __name__ == '__main__':
    unittest.main()
