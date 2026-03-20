import os
import glob

def clean_file(filepath):
    try:
        # Read the entire file first into memory
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        # Replace non-ASCII box characters and emojis
        replacements = {
            '\u2500': '-',
            '\u2705': '[V]',
            '\u274c': '[X]',
            '\u267b': '[R]',
            '\u1f4e6': '[P]',
            '\u1f680': '[S]',
            '\u1f4c2': '[D]',
            '\u23f9': '[S]',
            '\u2550': '=',
            '\u2551': '|',
            '\u2554': '+',
            '\u2557': '+',
            '\u255a': '+',
            '\u255d': '+',
            '\u2502': '|',
            '\u250c': '+',
            '\u2510': '+',
            '\u2514': '+',
            '\u2518': '+'
        }
        
        new_content = content
        for old, new in replacements.items():
            new_content = new_content.replace(old, new)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Cleaned {filepath}")
    except Exception as e:
        print(f"Error cleaning {filepath}: {e}")

# Clean all python files in backend and root ps1 files
paths = glob.glob('backend/*.py') + glob.glob('*.ps1')
for f in paths:
    clean_file(f)
