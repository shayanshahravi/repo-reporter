from collections import Counter

def analyze_repos(repos_data):
    """
    Analyzes a list of repository data to extract key statistics.

    Args:
        repos_data (list): A list of repository dictionaries from the GitHub API.

    Returns:
        dict: A dictionary containing analyzed insights, such as total stars,
              top repositories, and language distribution. Returns None if input is invalid.
    """
    if not repos_data:
        return None

    total_stars = 0
    total_forks = 0
    language_counter = Counter()
    
    # Sort repositories by star count in descending order
    # We handle the case where a repo might not have a 'stargazers_count' key
    sorted_repos = sorted(
        repos_data, 
        key=lambda repo: repo.get('stargazers_count', 0), 
        reverse=True
    )

    for repo in repos_data:
        total_stars += repo.get('stargazers_count', 0)
        total_forks += repo.get('forks_count', 0)
        
        # Count the primary language of each repository
        language = repo.get('language')
        if language:
            language_counter[language] += 1
            
    analysis = {
        "repo_count": len(repos_data),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "top_repos": sorted_repos[:5],  # Get the top 5 most starred repos
        "language_usage": language_counter.most_common(5) # Get the top 5 languages
    }
    
    return analysis