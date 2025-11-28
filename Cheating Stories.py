import streamlit as st
I import requests
from datetime import datetime, timedelta
# YouTube API Key
APLKEY = "AIzaSyCphqdTA2tJbgpxBOp-KnvyoPbeOOXKDAk*
YOUTUBE_SEARCH_URL =
*https://www.googleapis.com/youtube/v3/search*
YOUTUBE_VIDEO_URL=
*https://www.googleapis.com/youtube/v3/videos*
YOUTUBE_CHANNEL_URL =
"https://www.googleapis.com/youtube/v3/channels*

# Streamlit App Title
st.title("YouTube Viral Topics Tool")

# Input Fields
days = st.number_input(*Enter Days to Search (1-30):*, min_value=1,
max_value=30, value=5)
# List of broader keywords
keywords = [
*Affair Relationship Stories", "Reddit Update", "Reddit Relationship
Advice*. "Reddit Relationship".
"Reddit Cheating". "AITA Update", "Open Marriage", "Open Relationship".
*X BF Caught",
"Stories Cheat", "X GF Reddit", "AskReddit Surviving Infidelity", *GuriCan
Reddit"
"Cheating Story Actually Happened", "Cheating Story Real". True Cheating
Story".
"Reddit Cheating Story*. "R/Surviving Infidelity", "Surviving Infidelity"
"Reddit Marriage", "Wife Cheated | Can't Forgive", "Reddit AP", "Exposed
Wife",
"Cheat Exposed"
]

# Fetch Data Button
if st. button ("Fetch Data"):
try:
# Calculate date range
start_date = (datetime.utcnow") -
timedelta(days=int(days))).isoformat(*T") + *Z"
all _results = 0
# Iterate over the list of keyyords
for keyword in keywords
st.write(f'Searching for keyword: {keyword)")
# Define search parameters
search_params = (
"part": "snippet",






"q*: keyword,
"type": 'video",
*order": "viewCount",
*publishedAfter": start_date,
"maxResults": 5,
"key": API_KEY,
# Fetch video data
response = requests.get(YOUTUBE_SEARCH_URL,
params=search_params)
data = response.json()
# Check if "items* key exists
if "items" not in data or not data ("items"):
st.warning(f"No videos found for keyword: (keyword}")
continue

# Fetch video statistics
stats _params = ("part*: "statistics", "id": *.".join(video_ids), "key":
API_KEY)
stats_response = requests.get(YOUTUBE_VIDEO_URL.
params=stats_params)
stats_data = stats_response.json()

If "items" not in stats _data or not stats_data[items"]:
st.warning(P'Failed to fetch video statistics for keyword:
(keyword)")
continue
# Fetch channel statistics
channel_params = (part": "statistics", "id": *" join(channel _ids),
"key": AP|KEY)
channel_response = requests.get(YOUTUBE_CHANNEL_URL,
params=channel_params)
channel_data = channel_response.json()
if "items" not in channel_data or not channel _data["items"):
st.warning(f"Failed to fetch channel statistics for keyword:
(keyword) )
continue
stats = stats_data["items"|
channels = channel data("items"]

stats = stats_data["items"]
channels = channel_data [*items"]
# Collect results
for video, stat, channel in zip(videos, stats, channels):
title = video["snippet"] get ("title*, "N/A")
description = video["snippet"].get("description", **)[:200]
video url =
Phttps://www.youtube.com/watch?v=(video["id'][videold']}"
views = int(stat["statistics"] get("viewCount", 0))
subs = int(channel["statistics"] get("subscriberCount", 0))
if subs < 3000: # Only include channels with fewer than 3,000
subscribers
all_results.append(f
"Title": title,
"Description": description,

"URL": video_url,
"Views": views,
"Subscribers": subs
# Display results
if all_results:
st.success(f"Found (len(all_results)) results across all keywords!*)
for result in all_results:
st.markdown(
(***Title:** {result(Title']) In*
***Description:"* (result('Description"]) \n*
(*'*URL:** (Watch Video)(resulURLT) In*
p***Views:** (result("Views]) In*
***Subscribers:* (result['Subscribers"]}"
st.write(*-*)
else:
subscribers.")
st.warning(*No results found for channels with fewer than 3,000
except Exception as e:
st.error(f"An error occurred: {e)")
