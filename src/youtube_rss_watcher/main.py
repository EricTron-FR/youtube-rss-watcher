import json
import requests
import feedparser

DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/..."
CONFIG_FILE = "config.json"
STATE_FILE = "state.json"

def main():
    print("--------------- youtube-rss-watcher")
    read_config_file()

def read_config_file():
    print("--------------- read config file")
    with open(CONFIG_FILE, 'r') as file:
        list_youtuber = json.loads(file.read())

    for youtuber in list_youtuber:
        videos = parse_rss(youtuber['url'])
        last_video = read_state_file(youtuber['name'])

        for video in videos:
            if video.link == last_video:
                break
            send_video(video)   
        
        write_state_file(youtuber['name'],videos[0].link)

        

def parse_rss(url):
    print("--------------- get youtuber video")
    feed_data = feedparser.parse(url)
    videos = []
    for entry in feed_data.entries:
        if "shorts" in entry.link:
            continue
        videos.append(entry)
    
    return videos
        

def read_state_file(name):
    with open(STATE_FILE, 'r') as file:
        states = json.load(file)
    return states.get(name) 

def write_state_file(name, link):
    try:
        with open(STATE_FILE, 'r') as file:
            states = json.load(file)
    except FileNotFoundError:
        states = {}
    states[name] = link
    with open(STATE_FILE, 'w') as file:
        json.dump(states, file, indent=2)

def send_video(video):
    print("------ send video")

if __name__ == "__main__":
    main()
