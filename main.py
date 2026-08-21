import os
from src.coders_of_delhi.data_loader import load_data, save_data, display_users
from src.coders_of_delhi.data_cleaner import clean_data
from src.coders_of_delhi.recommender import find_people_you_may_know, find_pages_you_might_like

def main():
    print("--- Coders of Delhi Analysis ---\n")
    
    # 1. Load Data
    raw_data_path = os.path.join("data", "raw", "massive_data.json")
    print(f"Loading data from {raw_data_path}...")
    try:
        data = load_data(raw_data_path)
        print("Data loaded successfully.")
    except FileNotFoundError:
        print(f"Error: Could not find {raw_data_path}. Please check the data directory.")
        return

    # 2. Clean Data
    print("\nCleaning data...")
    cleaned_data = clean_data(data)
    
    processed_data_path = os.path.join("data", "processed", "cleaned_massive_data.json")
    save_data(cleaned_data, processed_data_path)
    print(f"Cleaned data saved to {processed_data_path}.")

    # 3. Recommendations
    test_user_id = 1
    print(f"\nGenerating recommendations for User ID {test_user_id}...")
    
    friend_suggestions = find_people_you_may_know(test_user_id, cleaned_data)
    print(f"People User {test_user_id} may know (IDs): {friend_suggestions}")
    
    page_suggestions = find_pages_you_might_like(test_user_id, cleaned_data)
    print(f"Pages User {test_user_id} might like (Page ID, Score): {page_suggestions}")

if __name__ == "__main__":
    main()
