import sys
import requests


def get_users():
    """Retrieve users from the API with error handling."""

    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        users = response.json()
        return users

    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        sys.exit(1)

    except ValueError:
        print("The server did not return valid JSON.")
        sys.exit(1)


def print_report(users):
    """Display a simple inventory report."""

    print("\nNETWORK USER REPORT")
    print("=" * 50)

    for user in users:
        print(f"Name    : {user['name']}")
        print(f"Email   : {user['email']}")
        print(f"Company : {user['company']['name']}")
        print(f"Phone   : {user['phone']}")
        print(f"Website : {user['website']}")
        print("-" * 50)

    print(f"\nTotal Users: {len(users)}")


def main():
    users = get_users()
    print_report(users)


if __name__ == "__main__":
    main()