"""Automation script for fetching sample API data and writing dated log files."""

from datetime import datetime

# Optional top-level import so generate_log() remains importable even in
# environments where only pytest (and not requirements.txt) is installed.
try:
    import requests
except ImportError:
    requests = None

DEFAULT_API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def generate_log(data):
    """Write a list of log entries to a timestamped text file and return its name.

    Args:
        data (list): Log entries to write, one per line.

    Returns:
        str: Filename matching the pattern ``log_YYYYMMDD.txt``.

    Raises:
        ValueError: If ``data`` is not a list.
    """
    # Validate input type before creating any file
    if not isinstance(data, list):
        raise ValueError("Input data must be a list.")

    # Generate filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write each entry on its own line (an empty list produces an empty file)
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data(url=DEFAULT_API_URL):
    """Fetch JSON data from a public API endpoint.

    Args:
        url (str): Target endpoint URL.

    Returns:
        dict: Parsed JSON payload on HTTP 200, or an empty dict on failure.
    """
    if requests is None:
        raise ImportError(
            "The 'requests' package is required. Install it with 'pip install -r requirements.txt'."
        )

    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
    except (requests.RequestException, ValueError):
        return {}
    return {}


def main():
    """Fetch a sample post title and write a dated log file."""
    log_data = ["User logged in", "User updated profile", "Report exported"]

    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    log_data.append(f"Fetched Post Title: {title}")
    generate_log(log_data)


if __name__ == "__main__":
    main()
