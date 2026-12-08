# Audiobooks (Arthur voice, Higgsfield elevenlabs_v4_turbo)

Current versions (v3, Dec 8: matched to the updated books; earlier v2, listening edits: labels cut, Part subtitles dropped, Chapter 1-27 spoken, longer section pauses):
- The Joint Reset: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/c93a3edf-ac17-4c22-8356-46eeaf586a86.mp3
- 7 Bad Habits: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/3378ac5b-778d-4233-89bb-e81884163913.mp3
- What Not to Buy: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/2c0c5288-5a73-4745-a6ea-8f82820587a9.mp3
- Parent Guide: https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/ad11ac4f-9f67-4571-a31c-df8c150c2318.mp3

How: raw parts (arthur_urls.txt) were word-transcribed in the Higgsfield sandbox (faster-whisper tiny.en),
paragraphs aligned, then rebuilt by align_build.py from listen_edits.json (build_edits.py). Chapter clips came
from one Arthur recording split by silence. Listening rules: no navigation labels ("Start here", "Want even bigger
text?", "Keep this page handy", print/fill-in lines), Part heading read alone, fine print once, no repeats.
Program (program.txt) not recorded yet.

Dec 8 update (v3): spoken scripts rebuilt from the current books (tools/audio/dec8/gen.py, script.json).
Unchanged paragraphs reused from v2; new or changed paragraphs, chapter numbers and chapter titles recorded fresh
with Arthur (plan.json, new_urls.txt). Leaves out navigation labels, buttons, web addresses, print/fill-in lines,
"turn the page", tag labels like "Try it today" and the sources list. Ending now says "Your copy of the book is in your email."
Checked by transcribing each finished file and comparing it with the script.
