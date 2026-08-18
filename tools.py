from crewai.tools import BaseTool
from youtube_transcript_api import YouTubeTranscriptApi
import re


class YouTubeTranscriptTool(BaseTool):
    name: str = "YouTube Transcript Tool"

    description: str = (
        "Extracts the transcript from a YouTube video. "
        "Input must be a YouTube video URL."
    )

    def _run(self, video_url: str) -> str:
        try:
            # Extract YouTube video ID
            match = re.search(
                r"(?:v=|youtu\.be/|youtube\.com/shorts/)([^&?/]+)",
                video_url
            )

            if not match:
                return "Invalid YouTube URL."

            video_id = match.group(1)

            # Create API client
            api = YouTubeTranscriptApi()

            # Fetch transcript
            transcript = api.fetch(video_id)

            # Convert transcript snippets to text
            text = " ".join(
                snippet.text for snippet in transcript
            )

            return text

        except Exception as e:
            return f"Could not retrieve transcript: {str(e)}"


yt_tool = YouTubeTranscriptTool()