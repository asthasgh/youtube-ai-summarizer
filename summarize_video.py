from youtube_transcript_api import YouTubeTranscriptApi

# Ask user for link
link = input("Enter YouTube link: ")

# Extract video ID
if "v=" in link:
    video_id = link.split("v=")[1].split("&")[0]
elif "youtu.be/" in link:
    video_id = link.split("youtu.be/")[1].split("?")[0]
else:
    print("Invalid YouTube link")
    exit()

# Fetch transcript
api = YouTubeTranscriptApi()
transcript = api.fetch(video_id, languages=['hi','en'])

# Convert transcript to text
text = " ".join([line.text for line in transcript])

# Simple summary
summary = text[:500]

print("\nVIDEO SUMMARY:\n")
print(summary)