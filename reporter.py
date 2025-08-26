def print_report(username, analysis_results):
    """
    Prints a formatted report of the GitHub repository analysis.

    Args:
        username (str): The GitHub username that was analyzed.
        analysis_results (dict): The dictionary of insights from the analyzer.
    """
    if not analysis_results:
        print("No analysis data to report.")
        return

    print("\n" + "="*50)
    print(f" GitHub Repository Report for: {username}")
    print("="*50)

    print(f"\n📊 General Stats:")
    print(f"  - Total Public Repositories: {analysis_results['repo_count']}")
    print(f"  - Total Stars ⭐: {analysis_results['total_stars']}")
    print(f"  - Total Forks 🍴: {analysis_results['total_forks']}")

    print("\n🏆 Top 5 Most Starred Repositories:")
    for repo in analysis_results['top_repos']:
        stars = repo.get('stargazers_count', 0)
        forks = repo.get('forks_count', 0)
        print(f"  - {repo['name']} (⭐ {stars} | 🍴 {forks})")

    print("\n💻 Top 5 Languages Used:")
    for lang, count in analysis_results['language_usage']:
        print(f"  - {lang} ({count} repositories)")
        
    print("\n" + "="*50)
    print(" End of Report")
    print("="*50 + "\n")