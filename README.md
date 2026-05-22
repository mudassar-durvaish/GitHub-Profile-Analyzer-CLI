# GitHub Profile Analyzer

A simple CLI tool that consumes the public GitHub API to fetch a user's basic profile stats, calculates their total stars across recent repositories, and provides a breakdown of the programming languages they use most often.

## How to run

1. Make sure you have Python 3 installed on your machine.
2. Open your terminal in this directory.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the script by passing a GitHub username as an argument:
   ```bash
   python github_analyzer.py <username>
   ```

**Example:**
```bash
python github_analyzer.py torvalds
```
