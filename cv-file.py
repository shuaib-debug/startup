#!/usr/bin/env python3
"""
Terminal CV Generator
File: terminal_cv_generator.py

What it does:
- Interactive terminal app to build a CV from user input
- Exports to plain text, Markdown, or PDF (PDF requires reportlab)

How to use:
1. Install dependencies (optional for PDF):
   pip install reportlab

2. Run:
   python3 terminal_cv_generator.py

Or with an output filename (optional):
   python3 terminal_cv_generator.py --output my_cv.pdf

Notes:
- The script prompts the user for sections (education, experience, projects, skills, certifications, languages).
- For repeating sections (experience, projects, education), enter multiple entries until asked to stop.
"""

import argparse
import datetime
import re
import textwrap
import sys
from pathlib import Path

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.units import inch
    REPORTLAB_AVAILABLE = True
except Exception:
    REPORTLAB_AVAILABLE = False


def ask(prompt, optional=False, validator=None, default=None):
    while True:
        if default is not None:
            reply = input(f"{prompt} [{default}]: ") or str(default)
        else:
            reply = input(f"{prompt}: ")
        if reply == "" and optional:
            return ""
        if validator:
            ok, msg = validator(reply)
            if ok:
                return reply
            else:
                print(f"Invalid input: {msg}")
