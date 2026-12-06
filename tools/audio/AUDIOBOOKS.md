# Audiobooks (Arthur voice, Higgsfield elevenlabs_v4_turbo)

Current versions (v2, listening edits: labels cut, Part subtitles dropped, Chapter 1-27 spoken, longer section pauses):
- The Joint Reset: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/db83b017-cab1-48dc-bfe6-1cd3be01b501.mp3
- 7 Bad Habits: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/5a1ab9f7-c36d-4660-80c3-729788f5a812.mp3
- What Not to Buy: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/39fdee45-b7fa-4d3c-83b1-7a402ed4806c.mp3
- Parent Guide: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/0bc7d229-01c1-45b6-893e-b2cfec457ee7.mp3

How: raw parts (arthur_urls.txt) were word-transcribed in the Higgsfield sandbox (faster-whisper tiny.en),
paragraphs aligned, then rebuilt by align_build.py from listen_edits.json (build_edits.py). Chapter clips came
from one Arthur recording split by silence. Listening rules: no navigation labels ("Start here", "Want even bigger
text?", "Keep this page handy", print/fill-in lines), Part heading read alone, fine print once, no repeats.
Program (program.txt) not recorded yet.
