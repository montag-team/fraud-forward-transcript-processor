# SRT Transcript Converter

Converts transcript files from `.txt` to `.srt` subtitle format with speaker names included in brackets.

## Usage

```bash
python3 convert_to_srt.py
```

The script will:
- Read all `.txt` files from the `input/` directory
- Convert each file to `.srt` format in the `output/` directory
- Create the output directory if it doesn't exist

## Input Format

The script expects transcript files in this format:
```
Line number| Header
Speaker Name (mm:ss.ms) or Speaker Name (hh:mm:ss.ms)
Dialogue text here
________________

Speaker Name (mm:ss.ms)
More dialogue text
________________
```

## Output Format

The generated `.srt` files follow standard subtitle format:
```
1
00:00:01,446 --> 00:00:01,446
[Speaker Name] Dialogue text here

2
00:00:16,028 --> 00:00:16,028
[Speaker Name] More dialogue text
```

## Features

- Handles both `mm:ss.ms` and `hh:mm:ss.ms` timestamp formats
- Automatically converts timestamps to SRT format (`hh:mm:ss,ms`)
- Includes speaker names in square brackets before each dialogue line
- Removes line numbers, separators, and other formatting artifacts
- Processes multiple files automatically
- Creates output directory as needed

## Requirements

- Python 3.x
- No external dependencies required

## Directory Structure

```
.
├── input/
│   └── transcript1.txt
├── output/
│   └── transcript1.srt  (generated)
└── convert_to_srt.py
```

## Example

Given an input file like:
```
002| Episode Transcript
Hailey Windham (00:01.446)
What is up fraud fighters and welcome to the show.
________________

Karen Boyer (01:18.193)
Great to be here today.
________________
```

The script will output:
```
1
00:00:01,446 --> 00:00:01,446
[Hailey Windham] What is up fraud fighters and welcome to the show.

2
00:01:18,193 --> 00:01:18,193
[Karen Boyer] Great to be here today.
```