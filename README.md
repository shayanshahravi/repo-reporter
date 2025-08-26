# GitHub Repo Reporter 📈

![License](https://img.shields.io/badge/License-MIT-blue.svg)

## Description

**Repo Reporter** is a Python command-line tool that fetches and analyzes a GitHub user's public repositories. By connecting to the official GitHub API, it generates a concise and insightful summary of a user's portfolio, highlighting their most popular projects and primary programming languages.

This project serves as a practical demonstration of working with external REST APIs, parsing JSON data, and presenting information in a clean, user-friendly format.

## Features

* **API Integration:** Connects directly to the GitHub API to fetch live, real-time data.
* **Comprehensive Stats:** Calculates and displays:
    * Total number of public repositories.
    * Total stars ⭐ and forks 🍴 across all repos.
* **Top Repository Analysis:** Identifies and lists the user's top 5 most-starred repositories.
* **Language Distribution:** Analyzes and shows the top 5 most frequently used programming languages in the user's projects.
* **Robust Error Handling:** Gracefully handles common issues such as invalid usernames or network errors.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/shayanshahravi/repo-reporter.git](https://github.com/shayanshahravi/repo-reporter.git)
    cd repo-reporter
    ```

2.  **Install the required dependencies:**
    This project requires the `requests` library. Install it using the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the script from your terminal, followed by the GitHub username you wish to analyze.

**Example Command:**

```bash
python main.py octocat