
from lib.generate_log import generate_log, fetch_data


if __name__ == "__main__":
    post = fetch_data()

    log_data = [
        f"Post ID: {post.get('id', 'Not found')}",
        f"Title: {post.get('title', 'No title found')}",
        f"Body: {post.get('body', 'No content found')}"
    ]

    generate_log(log_data)
