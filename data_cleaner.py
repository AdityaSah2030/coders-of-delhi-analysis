from typing import Dict, Any

def clean_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Clean the JSON dataset by removing invalid entries, duplicates, and inactive users.
    """
    # Remove users with missing or empty names, and strip whitespace from names
    valid_users = []
    for user in data.get("users", []):
        name = user.get("name", "").strip()
        if name:
            user["name"] = name
            valid_users.append(user)
    data["users"] = valid_users
    
    # Remove duplicate friends
    for user in data["users"]:
        user['friends'] = list(set(user.get('friends', [])))
        
    # Remove inactive users (users with no friends and no liked pages)
    data['users'] = [user for user in data['users'] if user.get('friends') or user.get('liked_pages')]

    # Remove duplicate pages
    unique_pages = {}
    for page in data.get('pages', []):
        unique_pages[page['id']] = page
    data['pages'] = list(unique_pages.values())
    
    return data
