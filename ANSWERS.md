# Assessment Answers

### 1. How to run
Make sure Python is installed. First, install the dependencies by running `pip install -r requirements.txt`. Then, you can run the tool directly from the terminal by passing a username: `python github_analyzer.py <github-username>`. 

### 2. Stack choice
I went with Python and the `requests` library. I chose Python because it's arguably the best language for writing quick, readable CLI scripts, and handling JSON API responses is very straightforward with dictionaries. 
A worse choice for this specific task would have been C++ or Java. While powerful, they are too heavy for a simple JSON fetching script and require compiling/build steps, making it much harder for someone to just clone and run instantly on a fresh machine.

### 3. One real edge case
One edge case my code handles is distinguishing between the API rate limit being hit and the user simply not existing. In `github_analyzer.py` on lines 13-18, I specifically check the `status_code`. If it's a 404, it tells the user the profile doesn't exist. If it's a 403, it warns about the rate limit. 
Without this handling, hitting the rate limit would just crash the script with an unhelpful `HTTPError`, or mistakenly tell the user that the profile they searched for doesn't exist.

### 4. AI usage
I wrote this entirely manually, without any direct AI generation or prompts. I only referenced the official GitHub REST API documentation to double-check the URL endpoints and the JSON payload structure for repositories.

### 5. Honest gap
Currently, the tool only fetches the first page of repositories (a maximum of 30 repos). This means the star count and language statistics aren't 100% accurate for developers with massive profiles. If I had another day, I would add pagination logic using the `Link` headers from the API response so it loops through and fetches every single repository before doing the math.
