# SRT Transcript Converter

Converts Fraud Forward transcript files from `.txt` to `.srt` subtitle format with speaker names included in brackets.

## Usage

Open `index.html` in any browser — no install or server needed.

1. Drag and drop a `.txt` transcript file onto the upload area (or click to browse).
2. The converted SRT content is displayed on the page.
3. Click **Download .srt** to save the file.

## Input format

```
Line number| Header
Speaker Name (mm:ss.ms) or Speaker Name (hh:mm:ss.ms)
Dialogue text here
________________

Speaker Name (mm:ss.ms)
More dialogue text
________________
```

## Output format

```
1
00:00:01,446 --> 00:00:02,446
[Speaker Name] Dialogue text here

2
00:00:16,028 --> 00:00:17,028
[Speaker Name] More dialogue text
```

## Features

- Handles both `mm:ss.ms` and `hh:mm:ss.ms` timestamp formats
- Automatically converts timestamps to SRT format (`hh:mm:ss,ms`)
- Includes speaker names in square brackets before each dialogue line
- Removes line numbers, separators, and other formatting artifacts