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

## Assignments

| Assignment | Topic | Folder |
| --- | --- | --- |
| 1 | Personal homepage using HTML and CSS | [Homepage](Assignments/01-Homepage/) |
| 2 | Shell scripting | [Shell scripting](Assignments/02-Shell-Scripting/) |
| 3 | Git | [Git](Assignments/03-Git/) |
| 4 | Sed and Python | [Sed and Python](Assignments/04-Sed-and-Python/) |
| 5 | Web scraping | [Web scraping](Assignments/05-Web-Scraping/) |
| 6 | Air quality data analysis | [Data analysis](Assignments/06-Data-Analysis/) |

## In-class work

| Topic | Folder |
| --- | --- |
| Shell scripting | [Shell-Scripting](In-Class/Shell-Scripting/) |
| Web scraping | [Web-Scraping](In-Class/Web-Scraping/) |
| Spreadsheets | [Spreadsheets](In-Class/Spreadsheets/) |
| Flask | [Flask](In-Class/Flask/) |
| Data analysis | [Data-Analysis](In-Class/Data-Analysis/) |
| Flask ORM | [Flask-ORM](In-Class/Flask-ORM/) |
| LaTeX | [LaTeX](In-Class/LaTeX/) |
| Agentic AI | [Agentic-AI](In-Class/Agentic-AI/) |

Each activity has its own folder. `Submission/` contains the submitted work;
`Instructions.md` and `Materials/` contain the activity prompt and supporting
files where provided.

## Course materials

[Materials](Materials/README.md) contains the lecture slides, example programs,
notebooks, and datasets, with a separate folder for each resource.

## Project

The course project is **OpenCity Surat**, a civic-data dashboard.

- [Intermediate project write-up](Projects/Intermediate-Submission/Submission/work.md)
- [Final project requirements](Projects/Final-Submission/Instructions.md)
- [OpenCity repository](https://github.com/QbitCloud/OpenCity)

## Requirements and run

Requirements depend on the activity. Shell exercises use Bash and Unix command-line
tools. Python exercises use Python 3 and the packages imported by each script or
notebook. Notebook activities can be opened in Jupyter; the spreadsheet examples
use openpyxl, and the analysis notebooks use pandas and plotting libraries.

Run scripts from their own activity directory so relative paths resolve correctly.
For example:

```sh
cd In-Class/Shell-Scripting/Submission
bash analyze.sh
```

Open `Assignments/01-Homepage/Submission/index.html` in a browser to view the homepage.
For Flask examples, install the dependencies used by the chosen example, including
Flask, Flask-WTF, WTForms, and Flask-SQLAlchemy where applicable, then run that
example from its `Submission/` directory. LaTeX work requires a TeX installation.

Dataset paths inside notebooks may need to be adjusted to the corresponding files
under `Materials/` on your machine.

## Course reference

[CS699 Software Lab on IITB Moodle](https://moodle.iitb.ac.in/course/view.php?id=419)
