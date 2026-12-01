import os
import sys
import requests

API_URL = os.getenv(
    "API_URL",
    "https://jsonplaceholder.typicode.com"
).rstrip("/") + "/posts"


# API functions

def list_posts():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def get_post(post_id):
    url = f"{API_URL}/{post_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def create_post(title, body, user_id):
    data = {
        "title": title,
        "body": body,
        "userId": user_id
    }

    response = requests.post(API_URL, json=data, timeout=10)
    response.raise_for_status()
    return response.json()


def delete_post(post_id):
    url = f"{API_URL}/{post_id}"
    response = requests.delete(url, timeout=10)
    response.raise_for_status()
    return response.status_code


# User interface

def main():
    print(f"Posts client for {API_URL}")

    while True:
        method = input(
            "\nMethod (GET, POST, DELETE) or Q to quit: "
        ).strip().upper()

        if method == "Q":
            print("Bye!")
            break

        if method not in ("GET", "POST", "DELETE"):
            print("please type GET, POST or DELETE")
            continue

        # GET
        if method == "GET":
            post_id = input(
                "Post id (press Enter for all posts): "
            ).strip()

            while post_id != "" and (
                not post_id.isdigit() or int(post_id) <= 0
            ):
                print("  id must be a whole number above 0")
                post_id = input(
                    "Post id (press Enter for all posts): "
                ).strip()

            try:
                if post_id == "":
                    posts = list_posts()
                    print(f"{len(posts)} posts. The first 5:")

                    for post in posts[:5]:
                        print(f"  {post['id']}. {post['title']}")

                else:
                    post = get_post(int(post_id))
                    print(post)

            except requests.exceptions.HTTPError as e:
                if e.response is not None and e.response.status_code == 404:
                    print(f"Post {post_id} not found.")
                else:
                    print(
                        f"error: request failed: {e}",
                        file=sys.stderr
                    )

            except requests.exceptions.RequestException as e:
                print(
                    f"error: request failed: {e}",
                    file=sys.stderr
                )

            continue

        # POST
        if method == "POST":
            title = input("Title: ").strip()

            while title == "":
                print("  title can't be empty")
                title = input("Title: ").strip()

            body = input("Body: ").strip()

            while body == "":
                print("  body can't be empty")
                body = input("Body: ").strip()

            user_id = input("User id: ").strip()

            while not user_id.isdigit() or int(user_id) <= 0:
                print("  user id must be a whole number above 0")
                user_id = input("User id: ").strip()

            try:
                post = create_post(title, body, int(user_id))

                print(f"Created post {post['id']} (status 201).")
                print(f"Post {post['id']} by user {post['userId']}")
                print(f"Title: {post['title']}")
                print()
                print(post["body"])

            except requests.exceptions.RequestException as e:
                print(
                    f"error: request failed: {e}",
                    file=sys.stderr
                )

            continue

        # DELETE
        if method == "DELETE":
            post_id = input("Post id to delete: ").strip()

            while not post_id.isdigit() or int(post_id) <= 0:
                print("  id must be a whole number above 0")
                post_id = input("Post id to delete: ").strip()

            try:
                status = delete_post(int(post_id))

                print(f"Deleted post {post_id} (status {status}).")
                print(
                    "Note: JSONPlaceholder only pretends. "
                    "GET it again and it's still there."
                )

            except requests.exceptions.HTTPError as e:
                if e.response is not None and e.response.status_code == 404:
                    print(f"Post {post_id} not found.")
                else:
                    print(
                        f"error: request failed: {e}",
                        file=sys.stderr
                    )

            except requests.exceptions.RequestException as e:
                print(
                    f"error: request failed: {e}",
                    file=sys.stderr
                )

            continue


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
