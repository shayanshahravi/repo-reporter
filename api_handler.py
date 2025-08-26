import requests

def fetch_user_repos(username):
    """
    Fetches ALL public repositories for a given GitHub username by handling pagination.

    Args:
        username (str): The GitHub username to look up.

    Returns:
        list: A list of all repository dictionaries.
              Returns None if the user is not found or an API error occurs.
    """
    api_url = f"https://api.github.com/users/{username}/repos"
    all_repos = []
    page = 1
    
    # Loop indefinitely until we run out of pages
    while True:
        try:
            # Request one page of results, with 100 items per page (the max)
            params = {'page': page, 'per_page': 100}
            response = requests.get(api_url, params=params, timeout=10)
            
            response.raise_for_status()
            
            repos_on_page = response.json()
            
            # If the current page has no repositories, we've reached the end
            if not repos_on_page:
                break
            
            # Add the repositories from the current page to our main list
            all_repos.extend(repos_on_page)
            
            # Prepare to request the next page
            page += 1

        except requests.exceptions.HTTPError as http_err:
            if response.status_code == 404:
                print(f"Error: GitHub user '{username}' not found.")
            else:
                print(f"HTTP error occurred: {http_err}")
            return None # Exit function on error
        except requests.exceptions.RequestException as req_err:
            print(f"A network error occurred: {req_err}")
            return None # Exit function on error
            
    return all_repos