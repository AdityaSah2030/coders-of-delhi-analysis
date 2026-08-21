from typing import Dict, Any, List, Tuple

def find_people_you_may_know(user_id: int, data: Dict[str, Any]) -> List[int]:
    """
    Suggest friends for a user based on mutual connections.
    """
    user_friends = {}
    for user in data.get('users', []):
        user_friends[user['id']] = set(user.get('friends', []))
        
    if user_id not in user_friends:
        return []

    direct_friends = user_friends[user_id]
    suggestions = {}
    
    for friend in direct_friends:
        # Prevent KeyError if friend is not in user_friends
        if friend not in user_friends:
            continue
            
        for mutual in user_friends[friend]:
            if mutual != user_id and mutual not in direct_friends:
                # Count mutual friends
                suggestions[mutual] = suggestions.get(mutual, 0) + 1
                
    sorted_suggestions = sorted(suggestions.items(), key=lambda x: x[1], reverse=True)   
    return [uid for uid, mutual_count in sorted_suggestions]


def find_pages_you_might_like(user_id: int, data: Dict[str, Any]) -> List[Tuple[int, int]]:
    """
    Suggest pages a user might like based on common interests with other users.
    Returns a list of tuples (page_id, score).
    """
    # Dictionary to store user interactions with pages
    user_pages = {}
    
    # Populate the dictionary
    for user in data.get('users', []):
        user_pages[user['id']] = set(user.get('liked_pages', []))

    # If the user is not found, return an empty list
    if user_id not in user_pages:
        return []
        
    user_liked_pages = user_pages[user_id]
    page_suggestion = {}

    for other_user, pages in user_pages.items():
        if other_user != user_id:
            shared_pages = user_liked_pages.intersection(pages)
            if not shared_pages:
                continue
            for page in pages:
                if page not in user_liked_pages:
                    page_suggestion[page] = page_suggestion.get(page, 0) + len(shared_pages)

    sorted_pages = sorted(page_suggestion.items(), key=lambda x: x[1], reverse=True)
    return [(page_id, score) for page_id, score in sorted_pages]
