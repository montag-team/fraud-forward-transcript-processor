#!/usr/bin/env python3
import re
from pathlib import Path

TIMESTAMP_PATTERN = r'(?:\d+:\d+:\d+(?:\.\d+)?|\d+:\d+(?:\.\d+)?)'
SPEAKER_LINE_PATTERN = rf'^([A-Za-z\s]+?) \(({TIMESTAMP_PATTERN})\):?\s*(.*?)$'
SEMICOLON_TIMESTAMP_LINE = r'^(\d{2};\d{2};\d{2};\d{2})\s*-\s*(\d{2};\d{2};\d{2};\d{2})$'

def parse_semicolon_time_to_srt(time_str):
    """Convert semicolon-separated timecode (hh;mm;ss;ff) to SRT format (hh:mm:ss,mmm)"""
    hours, minutes, seconds, frames = time_str.split(';')
    milliseconds = round(int(frames) * 1000 / 30)
    return f"{hours}:{minutes}:{seconds},{milliseconds:03d}"

def parse_time_to_srt(time_str):
    """Convert time format to SRT format"""
    # Handle mm:ss, mm:ss.ms, hh:mm:ss, and hh:mm:ss.ms formats.
    parts = time_str.split(':')

    if len(parts) == 2:
        hours = "00"
        minutes, seconds_part = parts
    elif len(parts) == 3:
        hours, minutes, seconds_part = parts
    else:
        return "00:00:00,000"

    if '.' in seconds_part:
        seconds, milliseconds = seconds_part.split('.', 1)
    else:
        seconds = seconds_part
        milliseconds = "000"

    return f"{hours.zfill(2)}:{minutes.zfill(2)}:{seconds.zfill(2)},{milliseconds[:3].ljust(3, '0')}"

def is_speaker_line(line):
    return re.match(SPEAKER_LINE_PATTERN, line)

def parse_speaker_line(line):
    return re.match(SPEAKER_LINE_PATTERN, line)

def clean_dialogue_text(dialogue_text, speaker):
    dialogue_text = ' '.join(dialogue_text).strip()
    return re.sub(r'^' + re.escape(speaker) + r'\s*', '', dialogue_text)

def next_srt_time(current_time_str):
    """Create a minimal non-zero end time for the subtitle cue."""
    hours, minutes, seconds_millis = parse_time_to_srt(current_time_str).split(':')
    seconds, milliseconds = seconds_millis.split(',')

    total_ms = (
        int(hours) * 3600 * 1000 +
        int(minutes) * 60 * 1000 +
        int(seconds) * 1000 +
        int(milliseconds) +
        1000
    )

    end_hours = total_ms // (3600 * 1000)
    total_ms %= 3600 * 1000
    end_minutes = total_ms // (60 * 1000)
    total_ms %= 60 * 1000
    end_seconds = total_ms // 1000
    end_milliseconds = total_ms % 1000

    return f"{end_hours:02}:{end_minutes:02}:{end_seconds:02},{end_milliseconds:03}"

def convert_txt_to_srt(input_file, output_file):
    """Convert transcript txt file to SRT subtitle format"""
    with open(input_file, 'r', encoding='utf-8-sig') as f:
        lines = f.readlines()
    
    srt_entries = []
    entry_number = 1
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()

        # Skip empty lines, separators, line numbers, and headers
        if not line or line.startswith('_____') or re.match(r'^\d+\|', line) or line.startswith('Fraud Forward'):
            i += 1
            continue

        # Check for semicolon timestamp line (e.g. "00;00;05;08 - 00;00;07;13")
        semicolon_match = re.match(SEMICOLON_TIMESTAMP_LINE, line)
        if semicolon_match:
            start_time = parse_semicolon_time_to_srt(semicolon_match.group(1))
            end_time = parse_semicolon_time_to_srt(semicolon_match.group(2))

            i += 1
            dialogue_lines = []
            while i < len(lines):
                next_line = lines[i].strip()
                if not next_line or re.match(SEMICOLON_TIMESTAMP_LINE, next_line):
                    break
                dialogue_lines.append(next_line)
                i += 1

            dialogue_text = ' '.join(dialogue_lines).strip()
            if dialogue_text:
                srt_entries.append({
                    'number': entry_number,
                    'start_time': start_time,
                    'end_time': end_time,
                    'speaker': None,
                    'text': dialogue_text
                })
                entry_number += 1
            continue

        # Check for speaker line with timestamp.
        speaker_match = parse_speaker_line(line)
        if speaker_match:
            speaker = speaker_match.group(1).strip()
            time_str = speaker_match.group(2)
            inline_text = speaker_match.group(3).strip()

            # Collect dialogue until next speaker, separator, or end
            i += 1
            dialogue_lines = []
            if inline_text:
                dialogue_lines.append(inline_text)

            while i < len(lines):
                next_line = lines[i].strip()

                # Stop if we hit a new speaker or separator
                if (is_speaker_line(next_line) or
                    next_line.startswith('_____')):
                    break

                # Skip line numbers and empty lines
                if not next_line or re.match(r'^\d+\|', next_line):
                    i += 1
                    continue

                dialogue_lines.append(next_line)
                i += 1

            # Join dialogue and clean it up
            dialogue_text = clean_dialogue_text(dialogue_lines, speaker)

            if dialogue_text:
                srt_entries.append({
                    'number': entry_number,
                    'start_time': parse_time_to_srt(time_str),
                    'end_time': next_srt_time(time_str),
                    'speaker': speaker,
                    'text': dialogue_text
                })
                entry_number += 1
        else:
            i += 1
    
    # Write SRT file
    with open(output_file, 'w', encoding='utf-8') as f:
        for entry in srt_entries:
            f.write(f"{entry['number']}\n")
            f.write(f"{entry['start_time']} --> {entry['end_time']}\n")
            if entry['speaker']:
                f.write(f"[{entry['speaker']}] {entry['text']}\n\n")
            else:
                f.write(f"{entry['text']}\n\n")

def main():
    input_dir = Path("input")
    output_dir = Path("output")
    
    # Create output directory if it doesn't exist
    output_dir.mkdir(exist_ok=True)
    
    # Process all txt files in input directory
    for txt_file in input_dir.glob("*.txt"):
        output_file = output_dir / f"{txt_file.stem}.srt"
        print(f"Converting {txt_file} to {output_file}")
        convert_txt_to_srt(txt_file, output_file)
        print(f"Successfully converted {txt_file.name}")

if __name__ == "__main__":
    main()