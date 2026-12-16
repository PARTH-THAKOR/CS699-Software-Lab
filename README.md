<h1 align="center">CS699 SOFTWARE LAB</h1>

<p align="center">
  <strong>Parthsinh R. Thakor</strong><br>
  Department of Computer Science and Engineering<br>
  IIT Bombay<br>
  parthsinh@cse.iitb.ac.in
</p>

## Overview

Coursework for **CS699: Software Lab**, IIT Bombay, Autumn 2026.
The lab covers Linux and shell scripting, Git, Python text processing and web
scraping, spreadsheets, data analysis and visualization, Flask, ORM, LaTeX,
and agentic AI.

## Lectures

| Lecture | Topic | Materials | In-Class | Assignment |
| --- | --- | --- | --- | --- |
| L1 | [Linux command line and personal homepage](L1-Linux-Command-Line/) | [Materials](L1-Linux-Command-Line/Materials/) | - | [Assignment](L1-Linux-Command-Line/Assignment/) |
| L2 | [Shell scripting](L2-Shell-Scripting/) | [Materials](L2-Shell-Scripting/Materials/) | [In-Class](L2-Shell-Scripting/In-Class/) | [Assignment](L2-Shell-Scripting/Assignment/) |
| L3 | [Git](L3-Git/) | [Materials](L3-Git/Materials/) | - | [Assignment](L3-Git/Assignment/) |
| L4 | [Text processing, Sed, and Python](L4-Text-Processing-and-Python/) | [Materials](L4-Text-Processing-and-Python/Materials/) | - | [Assignment](L4-Text-Processing-and-Python/Assignment/) |
| L5 | [Web scraping](L5-Web-Scraping/) | [Materials](L5-Web-Scraping/Materials/) | [In-Class](L5-Web-Scraping/In-Class/) | [Assignment](L5-Web-Scraping/Assignment/) |
| L6 | [Spreadsheets](L6-Spreadsheets/) | [Materials](L6-Spreadsheets/Materials/) | [In-Class](L6-Spreadsheets/In-Class/) | - |
| L7 | [Flask](L7-Flask/) | [Materials](L7-Flask/Materials/) | [In-Class](L7-Flask/In-Class/) | - |
| L8 | [Data analysis](L8-Data-Analysis/) | [Materials](L8-Data-Analysis/Materials/) | [In-Class](L8-Data-Analysis/In-Class/) | [Assignment](L8-Data-Analysis/Assignment/) |
| L9 | [Data visualization](L9-Data-Visualization/) | [Materials](L9-Data-Visualization/Materials/) | - | - |
| L10 | [Flask ORM](L10-Flask-ORM/) | [Materials](L10-Flask-ORM/Materials/) | [In-Class](L10-Flask-ORM/In-Class/) | - |
| L11 | [LaTeX and Make](L11-LaTeX-and-Make/) | [Materials](L11-LaTeX-and-Make/Materials/) | [In-Class](L11-LaTeX-and-Make/In-Class/) | - |
| L12 | [Agentic AI](L12-Agentic-AI/) | [Materials](L12-Agentic-AI/Materials/) | [In-Class](L12-Agentic-AI/In-Class/) | - |

Each lecture has its own `L<number>-<topic>` folder. Inside it:

- `In-Class/` contains the in-class exercises and submitted work.
- `Assignment/` contains the corresponding homework and its instructions.
- `Materials/` contains lecture slides, examples, notebooks, and datasets.

Only the folders relevant to that lecture are included. Activity prompts are in
`Instructions.md` alongside the corresponding work.

## Requirements and run

Requirements depend on the lecture. Shell exercises use Bash and Unix command-line
tools. Python exercises use Python 3 and the packages imported by each script or
notebook. Notebook activities can be opened in Jupyter; spreadsheet examples use
openpyxl, while analysis notebooks use pandas and plotting libraries.

Run scripts from their own activity directory so relative paths resolve correctly.
For example:

```sh
cd L2-Shell-Scripting/In-Class
bash analyze.sh
```

Open `L1-Linux-Command-Line/Assignment/index.html` in a browser to view the homepage.
For Flask examples, install the dependencies used by the chosen example, including
Flask, Flask-WTF, WTForms, and Flask-SQLAlchemy where applicable, then run that
example from its own folder. LaTeX work requires a TeX installation.

Dataset paths inside notebooks may need to be adjusted to the files in the
corresponding lecture's `Materials/` directory.

## Course reference

[CS699 Software Lab on IITB Moodle](https://moodle.iitb.ac.in/course/view.php?id=419)
