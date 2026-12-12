import requests

def fetch_random_user_freeapi():
    user = "https://randomuser.me/api/?results=2"
    response = requests.get(user)
    data = response.json()


    if data["error"]:
        raise Exception(data["error"])
    
    user_data = data["results"]
    
    username = f"{user_data[0]["name"]["title"]} {user_data[0]["name"]["first"]} {user_data[0]["name"]["last"]}"
    country = user_data[0]["location"]["country"]
    return username,country

def main():
    try:
        username,country = fetch_random_user_freeapi()
        print(f"username: {username} \n country: {country}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()