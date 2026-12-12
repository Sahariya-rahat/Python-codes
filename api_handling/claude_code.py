import requests

API_URL = "https://randomuser.me/api/"

def fetch_random_users(count=2):
    response = requests.get(API_URL, params={"results": count}, timeout=10)
    response.raise_for_status()
    data = response.json()

    # if "error" in data:
    #     raise Exception(data["error"])

    return [
        {
            "name": f"{u['name']['first']} {u['name']['last']}",
            "username": u["login"]["username"],
            "email": u["email"],
            "country": u["location"]["country"],
        }
        for u in data["results"]
    ]

def main():
    try:
        for i, user in enumerate(fetch_random_users(2), start=1):
            print(f"User {i}")
            print(f"  name:     {user['name']}")
            print(f"  username: {user['username']}")
            print(f"  email:    {user['email']}")
            print(f"  country:  {user['country']}")
    except requests.RequestException as e:
        print(f"Request failed: {e}")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()