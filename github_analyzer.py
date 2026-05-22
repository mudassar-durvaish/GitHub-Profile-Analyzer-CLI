import sys
import requests
import argparse
from requests.exceptions import Timeout, RequestException

def get_user_data(username):
    url = f"https://api.github.com/users/{username}"
    try:
        # Added a 5 second timeout to handle slow API responses
        response = requests.get(url, timeout=5)
        
        if response.status_code == 404:
            print(f"Oops! Couldn't find a GitHub user named '{username}'.")
            return None
        elif response.status_code == 403:
            print("Uh oh, we hit GitHub's API rate limit. Try again later.")
            return None
            
        response.raise_for_status()
        return response.json()
        
    except Timeout:
        print("The request timed out. GitHub might be having issues.")
        return None
    except RequestException as e:
        print(f"Network error occurred: {e}")
        return None

def get_repos(username):
    # Fetching the first page (up to 30 repos) sorted by recently updated
    url = f"https://api.github.com/users/{username}/repos?sort=updated"
    try:
        res = requests.get(url, timeout=5)
        if res.status_code in (404, 403):
            return [] # Handled in the main user fetch anyway
        res.raise_for_status()
        return res.json()
    except RequestException:
        return []

def main():
    parser = argparse.ArgumentParser(description="Analyze a GitHub user's profile and repo stats.")
    parser.add_argument("username", help="GitHub username to search for")
    args = parser.parse_args()
    
    username = args.username.strip()
    if not username:
        print("Please provide a valid input.")
        sys.exit(1)
        
    print(f"Fetching data for {username}...\n")
    
    user_info = get_user_data(username)
    if not user_info:
        sys.exit(1)
        
    print(f"Name: {user_info.get('name') or 'No name provided'}")
    print(f"Bio: {user_info.get('bio') or 'No bio'}")
    print(f"Followers: {user_info.get('followers')}")
    
    repos = get_repos(username)
    if not repos:
        print("\nNo public repos found, or couldn't fetch them.")
        sys.exit(0)
        
    print(f"\nAnalyzing {len(repos)} recent public repos...")
    
    languages = {}
    total_stars = 0
    most_starred = None
    highest_stars = -1
    
    for repo in repos:
        # Tally up stars
        stars = repo.get("stargazers_count", 0)
        total_stars += stars
        
        if stars > highest_stars:
            highest_stars = stars
            most_starred = repo.get("name")
            
        # Count primary languages
        lang = repo.get("language")
        if lang:
            languages[lang] = languages.get(lang, 0) + 1
            
    print(f"Total Stars (on recent repos): {total_stars}")
    if most_starred:
        print(f"Most Starred Repo: {most_starred} ({highest_stars} stars)")
        
    if languages:
        print("\nLanguage breakdown (by repo count):")
        # Sort languages by frequency descending
        sorted_langs = sorted(languages.items(), key=lambda x: x[1], reverse=True)
        for lang, count in sorted_langs:
            print(f"- {lang}: {count} repos")

if __name__ == "__main__":
    main()
