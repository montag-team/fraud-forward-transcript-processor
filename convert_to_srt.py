#!/usr/bin/env python3
import re
import os
import sys
from pathlib import Path

def parse_time_to_srt(time_str):
    """Convert time format to SRT format"""
    # Handle both mm:ss.ms and hh:mm:ss.ms formats
    match = re.match(r'(?:(\d+):)?(\d+):(\d+)\.(\d+)', time_str)
    if match:
        hours = match.group(1) if match.group(1) else "00"
        minutes = match.group(2)
        seconds = match.group(3)
        milliseconds = match.group(4)
        return f"{hours.zfill(2)}:{minutes.zfill(2)}:{seconds.zfill(2)},{milliseconds.ljust(3, '0')}"
    return "00:00:00,000"

def convert_txt_to_srt(input_file, output_file):
    """Convert transcript txt file to SRT subtitle format"""
    with open(input_file, 'r', encoding='utf-8') as f:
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
        
        # Check for speaker line with timestamp (handles both mm:ss.ms and hh:mm:ss.ms)
        speaker_match = re.match(r'^([A-Za-z\s]+?) \((\d+:\d+:\d+\.\d+|\d+:\d+\.\d+)\)$', line)
        if speaker_match:
            speaker = speaker_match.group(1).strip()
            time_str = speaker_match.group(2)
            
            # Collect dialogue until next speaker, separator, or end
            i += 1
            dialogue_lines = []
            
            while i < len(lines):
                next_line = lines[i].strip()
                
                # Stop if we hit a new speaker or separator
                if (re.match(r'^[A-Za-z\s]+? \((\d+:\d+:\d+\.\d+|\d+:\d+\.\d+)\)$', next_line) or 
                    next_line.startswith('_____')):
                    break
                    
                # Skip line numbers and empty lines
                if not next_line or re.match(r'^\d+\|', next_line):
                    i += 1
                    continue
                
                dialogue_lines.append(next_line)
                i += 1
            
            # Join dialogue and clean it up
            dialogue_text = ' '.join(dialogue_lines).strip()
            
            # Remove any remaining speaker names that might be in the dialogue
            dialogue_text = re.sub(r'^' + re.escape(speaker) + r'\s*', '', dialogue_text)
            
            if dialogue_text:
                srt_entries.append({
                    'number': entry_number,
                    'time': parse_time_to_srt(time_str),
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
            f.write(f"{entry['time']} --> {entry['time']}\n")
            f.write(f"[{entry['speaker']}] {entry['text']}\n\n")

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