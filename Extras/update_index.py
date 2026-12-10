'''
> Date Created: 18/04/2026
> Dates of Update: 07/12/2026, 11/12/2026
> Author: Ishaan Rastogi
> Purpose: Script to quickly update the Quick Index in README.md
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working

NOTES-
 To run it, type this in terminal:
 python Extras/update_index.py

'''

import os
import re
from pathlib import Path

def _extract_latest_date(raw_updates):
    """Return the most recent date string found in a Dates of Update value."""
    candidates = re.findall(r'\d{1,4}[-/]\d{1,2}[-/]\d{1,4}', raw_updates)
    if not candidates:
        return "N/A"

    def sort_key(date_str):
        tokens = re.split(r'[-/]', date_str)
        parts = [int(p) for p in tokens]
        # Support YYYY/MM/DD and DD/MM/YYYY (default)
        if len(tokens[0]) == 4:
            return (parts[0], parts[1], parts[2])
        return (parts[2], parts[1], parts[0])

    try:
        return max(candidates, key=sort_key)
    except (ValueError, IndexError):
        return candidates[-1]

def parse_file(filepath):
    purpose = "N/A"
    date_created = "N/A"
    latest_update = "N/A"
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            # Read first 1000 characters to find the metadata header
            content = f.read(1000)
            
            purpose_match = re.search(r'(?:>\s*Purpose:|Purpose:)\s*(.+)', content, re.IGNORECASE)
            if purpose_match:
                purpose = purpose_match.group(1).strip()
                
            date_match = re.search(r'(?:>\s*Date Created:|Date:)\s*([\d\-/]+)', content, re.IGNORECASE)
            if date_match:
                date_created = date_match.group(1).strip()

            update_match = re.search(
                r'(?:>\s*(?:Dates? of Update|Latest Update):|(?:Dates? of Update|Latest Update):)[ \t]*(.*)',
                content,
                re.IGNORECASE,
            )
            if update_match:
                latest_update = _extract_latest_date(update_match.group(1).strip())
    except Exception:
        pass
            
    return purpose, date_created, latest_update

def natural_key(text):
    """
    Sorts strings containing numbers in a natural way (e.g. 2 comes before 10).
    Pads numbers with leading zeros for reliable string comparison.
    """
    return [f"{int(c):06d}" if c.isdigit() else c.lower() for c in re.split(r'(\d+)', str(text))]

def get_markdown_for_dir(base_dir_path, ext_list, project_root, exclude_dirs=None):
    path = project_root / base_dir_path
    if not path.exists():
        return ""

    excluded = {d.lower() for d in (exclude_dirs or ())}

    # 1. Collect all matching files traversing the tree
    files = []
    for ext in ext_list:
        for f in path.rglob(f"*{ext}"):
            rel_parts = f.relative_to(path).parts
            if rel_parts and rel_parts[0].lower() in excluded:
                continue
            files.append(f)

    # 2. Group files by immediate relative directory acting as heading
    grouped_files = {}
    for f in files:
        try:
            rel_parent = f.parent.relative_to(path)
            group_name = str(rel_parent).replace('\\', '/')
            if group_name == ".":
                group_name = "(Root)"
        except ValueError:
            group_name = "(Root)"

        if group_name not in grouped_files:
            grouped_files[group_name] = []
        grouped_files[group_name].append(f)

    # 3. Sort groups and prioritize "(Root)" folder if it exists
    groups = sorted(list(grouped_files.keys()), key=natural_key)
    if "(Root)" in groups:
        groups.remove("(Root)")
        groups.insert(0, "(Root)")

    output = ""
    # 4. Generate markdown tables for each group
    for group in groups:
        if group != "(Root)":
            output += f"#### {group}\n\n"

        group_files = sorted(grouped_files[group], key=lambda f: (natural_key(f.stem), f.suffix.lower()))

        table = "| S. No. | Purpose | Date |\n| --- | --- | --- |\n"
        s_no = 1
        for f_path in group_files:
            purpose, date_created, latest_update = parse_file(f_path)
            display_date = latest_update if latest_update != "N/A" else date_created

            # Absolute to relative URL format for correct Markdown hyperlink
            rel_path = str(f_path.relative_to(project_root))
            link = rel_path.replace('\\', '/').replace(" ", "%20")

            table += f"| [{s_no}]({link}) | {purpose} | {display_date} |\n"
            s_no += 1

        output += table + "\n"

    return output

def update_readme():
    try:
        # Resolve the root automatically based on this script's location
        project_root = Path(__file__).parent.parent.resolve()
        readme_path = project_root / "README.md"
        
        if not readme_path.exists():
            print("README.md not found in the project root directory!")
            return

        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # The region bounds between which the markdown script gets generated
        start_marker = "## Quick Index"
        end_marker = "## Repository Map"
        
        start_idx = content.find(start_marker)
        if start_idx == -1: 
            print("'## Quick Index' not found in README.md")
            return
        start_idx += len(start_marker)
        
        end_idx = content.find(end_marker)
        if end_idx == -1: 
            print("'## Repository Map' not found in README.md")
            return
        
        # Build new index contents
        new_index = (
            "\n\n**Sections:** "
            "[1. Data Structures & Algorithms](#1-data-structures--algorithms) · "
            "[2. Python Fundamentals & OOPs](#2-python-fundamentals--oops) · "
            "[3. Practice Projects](#3-practice-projects) · "
            "[Repository Map](#repository-map)\n\n"
        )

        new_index += "### 1. [Data Structures & Algorithms](python/DSA/)\n\n"
        new_index += get_markdown_for_dir("python/DSA", [".py"], project_root)

        new_index += "### 2. [Python Fundamentals & OOPs](python/)\n\n"
        new_index += get_markdown_for_dir("python", [".py"], project_root, exclude_dirs={"DSA", "Practice Projects"})

        new_index += "### 3. [Practice Projects](python/Practice%20Projects/)\n\n"
        new_index += get_markdown_for_dir("python/Practice Projects", [".py"], project_root)
        
        # Inject our generated layout back between markers
        updated_content = content[:start_idx] + new_index + content[end_idx:]
        
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(updated_content)
            
        print("Successfully updated the Quick Index in README.md!")
        
    except Exception as e:
        print(f"Error occurred while updating README: {e}")

if __name__ == '__main__':
    update_readme()
