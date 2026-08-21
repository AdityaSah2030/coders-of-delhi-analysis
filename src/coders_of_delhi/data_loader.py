import json
import os
from typing import Dict, Any

def load_data(filename: str) -> Dict[str, Any]:
    """
    Load data from a JSON file.
    """
    if not os.path.exists(filename):
        raise FileNotFoundError(f"The file {filename} does not exist.")
        
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data

def save_data(data: Dict[str, Any], filename: str) -> None:
    """
    Save data to a JSON file.
    """
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def display_users(data: Dict[str, Any]) -> None:
    """
    Display users, their connections, and pages.
    """
    print("Users and their connections:")
    for user in data.get('users', []):
        print(f"ID:{user['id']} - {user.get('name', 'Unknown')} is friends with: {user.get('friends', [])} and liked pages are {user.get('liked_pages', [])}")
        
    print("\nPages Information:")
    for page in data.get('pages', []):
        print(f"{page['id']}: {page['name']}")
