# Data Science Tools and Skills

[Course number], UC San Diego, Winter 2027. An informal seminar on the software tools of Data Science classes, for freshmen and the occasional sophomore. Python is the only prerequisite.

| Item | Detail |
|----|----|
| Instructor | [Instructor name and contact] |
| Meetings | Planned for Tuesday and Thursday, 3:30 to 5:00 p.m., January 5 to March 11, 2027. Time to be confirmed |
| Location | To be confirmed |

## Schedule

| No. | Week | Date | Topic |
|----|----|----|----|
| 1 | 1 | Tu Jan 5 | Files and folders |
| 2 | 1 | Th Jan 7 | File search and a first script |
| 3 | 2 | Tu Jan 12 | VS Code, virtual environments and scripts |
| 4 | 2 | Th Jan 14 | Tracebacks, debugger and notebooks |
| 5 | 3 | Tu Jan 19 | Git local history |
| 6 | 3 | Th Jan 21 | GitHub and README files |
| 7 | 4 | Tu Jan 26 | Tests and docstrings |
| 8 | 4 | Th Jan 28 | AI coding assistants |
| 9 | 5 | Tu Feb 2 | Docker containers |
| 10 | 5 | Th Feb 4 | Docker images |
| 11 | 6 | Tu Feb 9 | SSH, file copies and tmux |
| 12 | 6 | Th Feb 11 | Jobs on DSMLP |
| 13 | 7 | Tu Feb 16 | SQL selection and aggregates |
| 14 | 7 | Th Feb 18 | SQL joins and Python queries |
| 15 | 8 | Tu Feb 23 | Fresh clone with a partner |
| 16 | 8 | Th Feb 25 | Fixes and final submission |
| 17 | 9 | Tu Mar 2 | Internship interviews, profile and resume |
| 18 | 9 | Th Mar 4 | Behavioral and technical explanation |
| 19 | 10 | Tu Mar 9 | Mock interviews on project code |
| 20 | 10 | Th Mar 11 | Mock interviews on project tools |

Details are in `syllabus/syllabus.tex` and `syllabus/project.tex`. See [REQUIREMENTS.md](REQUIREMENTS.md) for software.

## Repository layout

| Path | Contents |
|----|----|
| `syllabus/` | Syllabus and course project |
| `slides/` | 20 decks and the shared preamble |
| `handouts/week_N/` | Student worksheets |
| `instructor/week_N/` | Instructor notes and answer keys |
| `instructor/data/` | Synthetic practice data generator |
| `instructor/movie-stats/` | Reference solution of the course project |
| `lecturenotes.tex` | Shared look of the syllabus, worksheets and instructor files |
| `scripts/` | Attendance QR code and tally scripts |

Answer keys are part of this repository. Keep it private while the course runs, or remove `instructor/` before publishing.

## Building

Run each command from the folder that holds the file, twice for slides and three times for the rest so that page counts and contents settle.

| Documents | Command |
|----|----|
| Slides | `lualatex FILE.tex` |
| Syllabus, worksheets, instructor files | `xelatex FILE.tex` |

Slides show speaker notes on a second screen. For an audience-only PDF, comment out `\setbeameroption{show notes on second screen=right}` in `slides/preamble.tex`.

Synthetic practice data comes from `python instructor/data/make_data.py`.

## Attendance QR code

Attendance is not required. For an optional head count, run `python scripts/make_qr_attendance.py` with a form link and rebuild the slides. The older `scripts/attendance.py` prints a pass list from the retired course and is not used.

## License

[Educational Community License, Version 2.0](LICENSE).
