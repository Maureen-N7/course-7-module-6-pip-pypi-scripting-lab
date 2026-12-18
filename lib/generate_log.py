
from datetime import datetime
import os
import requests


# Function to generate a log file
def generate_log(data):

    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Input must be a list.")

    # STEP 2: Generate filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write log entries into the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Print confirmation message
    print(f"Log written to {filename}")

    # Return filename
    return filename


# Function to fetch data from an API
def fetch_data():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    if response.status_code == 200:
        return response.json()

    return {}


# Main execution block
if __name__ == "__main__":

    # Fetch information from the API
    post = fetch_data()

    # Convert API information into a list
    log_data = [
        f"Post ID: {post.get('id', 'Not found')}",
        f"Title: {post.get('title', 'No title found')}",
        f"Body: {post.get('body', 'No content found')}"
    ]

    # Generate the log file
    generate_log(log_data)
