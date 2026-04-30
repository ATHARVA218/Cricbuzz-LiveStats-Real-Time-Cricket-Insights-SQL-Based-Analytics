import requests

def get_live_matches():
    url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

    headers = {
        "X-RapidAPI-Key": "15a2ce6546msha53435b4cd64509p153c1bjsn29ff3a6a965e",
        "X-RapidAPI-Host": "cricbuzz-cricket.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers)
    return response.json()


# TEST ONLY
if __name__ == "__main__":
    data = get_live_matches()
    print(data)