# Audiobooks (Arthur voice, Higgsfield elevenlabs_v4_turbo)

Current versions (v2, listening edits: labels cut, Part subtitles dropped, Chapter 1-27 spoken, longer section pauses):
- The Joint Reset: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/680b0dc2-2ef5-4883-8170-dc9a74878c88.mp3
- 7 Bad Habits: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/bb4fd4f9-c7fe-4fc3-a912-66c88660d8b8.mp3
- What Not to Buy: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/dc77ebcf-35fa-411c-9cd6-ebc5cdd627d8.mp3
- Parent Guide: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/940413d0-7035-406a-9e2c-88accace9b75.mp3

How: raw parts (arthur_urls.txt) were word-transcribed in the Higgsfield sandbox (faster-whisper tiny.en),
paragraphs aligned, then rebuilt by align_build.py from listen_edits.json (build_edits.py). Chapter clips came
from one Arthur recording split by silence. Listening rules: no navigation labels ("Start here", "Want even bigger
text?", "Keep this page handy", print/fill-in lines), Part heading read alone, fine print once, no repeats.
Program (program.txt) not recorded yet.
