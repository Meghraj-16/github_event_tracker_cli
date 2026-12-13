import requests
import sys
from rich import print as rich_print

def get_github_user(username):
    url=f"https://api.github.com/users/{username}/events"
    response = requests.get(url)
    if (response.status_code == 200):
        event=response.json()
        latest_event = event
        rich_print(f"Latest event activities for [bold green]User: {username}[/bold green]")
        for event in latest_event:
            # Covering only the most common events
            if event['type'] == 'IssueCommentEvent':
                rich_print(f"- :smiley: commented on issue {event['payload']['issue']['number']}")
            elif event['type'] == 'PushEvent':
                rich_print(f"- :smiley: pushed to {event['repo']['name']}")
            elif event['type'] == 'IssuesEvent':
                rich_print(f"- :smiley: created issue {event['payload']['issue']['number']}")
            elif event['type'] == 'WatchEvent':
                rich_print(f"- :smiley: starred {event['repo']['name']}")
            elif event['type'] == 'PullRequestEvent':
                rich_print(f"- :smiley: created pull request {event['payload']['pull_request']['number']}")
            elif event['type'] == 'PullRequestReviewEvent':
                rich_print(f"- :smiley: reviewed pull request {event['payload']['pull_request']['number']}")
            elif event['type'] == 'PullRequestReviewCommentEvent':
                rich_print(f"- :smiley: commented on pull request {event['payload']['pull_request']['number']}")
            elif event['type'] == 'CreateEvent':
                rich_print(f"- :smiley: created {event['payload']['ref_type']} {event['payload']['ref']}")
            else:
                rich_print(f"- :smiley: {event['type']}")
    else:
        rich_print(f"Error fetching events for {username}: {response.status_code}")

if __name__ == "__main__":
    if len(sys.argv)>1 :
        username=sys.argv[1]
        get_github_user(username)
    else:
        rich_print("Please provide a GitHub username as an argument.")