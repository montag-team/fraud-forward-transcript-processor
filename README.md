# SRT Transcript Converter

Converts Fraud Forward transcript files from `.txt` to `.srt` subtitle format with speaker names included in brackets.

## Usage

Open `index.html` in any browser — no install or server needed.

1. Drag and drop a `.txt` transcript file onto the upload area (or click to browse).
2. The converted SRT content is displayed on the page.
3. Click **Download .srt** to save the file.

## Input format

The converter understands the one-line-per-turn transcripts, where a speaker
line can be followed by any number of continuation lines belonging to the same
speaker. A blank line starts a new paragraph within that turn, and each
paragraph becomes its own cue:

```
Jaanus Uudmäe (0:00): I think the fraud rate was like 5% of the overall revenue.
Chen Zamir (0:05): Wow.
Jaanus Uudmäe (0:06): You have somebody, you know, the CEO's friend gets blocked...
Processers always manage to surprise you and come up with something different.
```

It also handles the older block format:

```
Line number| Header
Speaker Name (mm:ss.ms) or Speaker Name (hh:mm:ss.ms)
Dialogue text here
________________

Speaker Name (mm:ss.ms)
More dialogue text
________________
```

and semicolon timestamps:

```
00;00;05;08 - 00;00;07;13
Dialogue text here
```

## Output format

Each blank-line-separated paragraph becomes one subtitle cue, wrapped at 42
characters per line, and cues are spread across the gap until the next speaker's
timestamp. The speaker name is included in square brackets at the start of every
cue:

```
1
00:00:00,000 --> 00:00:03,000
[Jaanus Uudmäe] I think the fraud rate was
like 5% of the overall revenue.

2
00:00:03,000 --> 00:00:05,000
[Jaanus Uudmäe] That surprised me, because
most processors report a much lower rate.

3
00:00:05,000 --> 00:00:06,000
[Chen Zamir] Wow.
```

Turns made of several paragraphs produce one cue per paragraph, and a paragraph
that has several sentences stays together instead of being split into
sentence-sized entries.

## Features

- Handles both `mm:ss.ms` and `hh:mm:ss.ms` timestamp formats, plus `mm:ss`
- Automatically converts timestamps to SRT format (`hh:mm:ss,ms`)
- Recognizes accented and bracketed speaker names (`Jaanus Uudmäe`, `[Ad Break`)
- Ignores a UTF-8 BOM so the first speaker line is not dropped
- Keeps each paragraph as one cue instead of splitting it into sentences
- Wraps cues at 42 characters per line
- Includes the speaker name in square brackets at the start of every cue
- Removes line numbers, separators, and other formatting artifacts
