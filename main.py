import argparse
from src.api_handler import fetch_user_repos
from src.analyzer import analyze_repos
from src.reporter import print_report

def main():
    """
    The main function to run the GitHub Repo Reporter application.
    
    It parses command-line arguments, fetches repo data, analyzes it,
    and prints a final report.
    """
    # --- 1. Setup Argument Parser ---
    parser = argparse.ArgumentParser(
        description="A tool to generate a report of a GitHub user's public repositories."
    )
    parser.add_argument(
        "username", 
        type=str, 
        help="The GitHub username to generate a report for."
    )
    args = parser.parse_args()
    
    print(f"Fetching repository data for '{args.username}'...")

    # --- 2. Fetch Data ---
    repo_data = fetch_user_repos(args.username)
    
    if repo_data is None:
        print("Could not retrieve repository data. Exiting.")
        return

    # --- 3. Analyze Data ---
    analyzed_data = analyze_repos(repo_data)
    
    if analyzed_data is None:
        print("No repositories found to analyze. Exiting.")
        return
        
    # --- 4. Print Report ---
    print_report(args.username, analyzed_data)

if __name__ == "__main__":
    main()