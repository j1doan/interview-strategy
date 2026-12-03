# Data Science and Engineering Internship Interview Preparation

[Course number], UC San Diego, Winter 2027

| Item | Detail |
|----|----|
| Instructor | [Instructor name and contact] |
| Meetings | Tuesday and Thursday, 3:30 to 5:00 p.m., January 5 to March 11, 2027 |
| Location | [Location] |
| Audience | Freshman and sophomore data science and engineering students looking for a first internship |
| Prerequisite | Python programming |
| Credit and grading | No credit. Pass or no pass |
| Homework | None required. Practice happens in class, and you can take worksheets home |

## Course description

This course gets you ready for first internship interviews. You work with the terminal, Git, testing, SQL, Docker, remote machines and AI coding assistants, solve short beginner algorithm problems and practice talking about your own work. If you have a file ending in `_final_FINALv2`, the early meetings on Git are for you.

## Learning outcomes

By the end of the quarter you should be able to

- solve a short coding problem out loud, test it and say how its cost grows;
- save and share work with Git and GitHub;
- write basic tests and SQL queries, and check code that an AI assistant wrote;
- explain what the terminal, Docker and a remote machine are for;
- answer behavioral questions and describe a piece of your technical work.

## Meeting format

Each meeting lasts 90 minutes. The first 30 are slides with live demonstrations. In the other 60 you work through a printed worksheet in pairs or small groups.

## Schedule

| No. | Week | Date | Topic | Coding practice |
|----|----|----|----|----|
| 1 | 1 | Tu Jan 5 | First internship interviews | Most common genre |
| 2 | 1 | Th Jan 7 | Command line, files, paths, search | Count matching lines |
| 3 | 2 | Tu Jan 12 | Python scripts and virtual environments | Remove duplicates |
| 4 | 2 | Th Jan 14 | Tracebacks, debugger, asking for help | Second largest value |
| 5 | 3 | Tu Jan 19 | Git local history | None |
| 6 | 3 | Th Jan 21 | GitHub branches and pull requests | Merge two sorted lists |
| 7 | 4 | Tu Jan 26 | GitHub profile and resume | None |
| 8 | 4 | Th Jan 28 | Testing with pytest | Median with edge cases |
| 9 | 5 | Tu Feb 2 | Big-O, hash maps and sets | Two sum, anagram |
| 10 | 5 | Th Feb 4 | AI coding assistants | Ratings per movie |
| 11 | 6 | Tu Feb 9 | SQL filtering and aggregates | Query practice |
| 12 | 6 | Th Feb 11 | SQL keys and joins | Query practice |
| 13 | 7 | Tu Feb 16 | Two pointers and stacks | Palindrome, parentheses |
| 14 | 7 | Th Feb 18 | Docker images and containers | None |
| 15 | 8 | Tu Feb 23 | Remote machines with SSH and tmux | None |
| 16 | 8 | Th Feb 25 | pandas and notebooks | Group and average |
| 17 | 9 | Tu Mar 2 | Behavioral interviews | None |
| 18 | 9 | Th Mar 4 | Explaining technical work | None |
| 19 | 10 | Tu Mar 9 | Mock coding and SQL interviews | Mixed review |
| 20 | 10 | Th Mar 11 | Mock behavioral and tool interviews | None |

Martin Luther King, Jr. Day (January 18) and Presidents' Day (February 15) are Mondays, so no meeting is lost. Dates follow the UC San Diego academic calendar for 2026 to 2027.

## Passing the course

Attend at least 80% of meetings, which is 16 of 20. If you need to miss more than four, you must tell the instructor.

Attendance is recorded when you scan the QR code on the first or last slide.

## Equipment

Bring a laptop running Windows, macOS or Linux, and its charger. Software gets installed in class, starting with Python and a terminal in week 1. See [REQUIREMENTS.md](REQUIREMENTS.md).

## AI assistants

AI coding assistants become a course topic in week 5. Keep them closed during mock interviews and timed coding practice unless the exercise says otherwise. Your other UC San Diego courses set their own rules on AI use.

## Policies

### Academic integrity

The UC San Diego Policy on Integrity of Scholarship applies.

### Accessibility

If you need accommodations, contact the Office for Students with Disabilities and share your authorization letter with the instructor early in the quarter.

### Illness

Stay home when you are ill. The attendance allowance covers those absences.

## After this course

A separate spring course is built around a project. AI does much of the project work while you apply these tools, and the focus is your engineering skill.

## Repository layout

| Path | Contents |
|----|----|
| `syllabus/` | Syllabus |
| `slides/` | 20 decks and the shared preamble |
| `handouts/week_N/` | Student worksheets |
| `instructor/week_N/` | Instructor notes and answer keys |
| `instructor/data/` | Synthetic practice data generator |
| `lecturenotes.tex` | Shared look of the syllabus, worksheets and instructor files |
| `scripts/` | Attendance QR code and PASS/FAIL scripts |

Answer keys are part of this repository. Keep it private while the course runs, or remove `instructor/` before publishing.

## Building

Run each command from the folder that holds the file, twice for slides and three times for the rest so that page counts and contents settle.

| Documents | Command |
|----|----|
| Slides | `lualatex FILE.tex` |
| Syllabus, worksheets, instructor files | `xelatex FILE.tex` |

Slides show speaker notes on a second screen. For an audience-only PDF, comment out `\setbeameroption{show notes on second screen=right}` in `slides/preamble.tex`.

Synthetic practice data comes from `python instructor/data/make_data.py`.

## Attendance

1. At the start of the term, run `python scripts/make_qr_attendance.py` and paste the Google Forms link. It writes `slides/qr.png`.
2. Rebuild the slides. The same code appears on the title and closing slides of every deck.
3. The form collects email, name and date of attendance. Use a date question for the date.
4. At the end of the term, export the responses as CSV and run `python scripts/attendance.py responses.csv`.

The script counts each student once per session date, passes students with at least 16 sessions and lists the session count for the rest. Rows with dates outside the 20 meetings are printed for a manual check. A student who never submitted the form does not appear in either list.

## License

[Educational Community License, Version 2.0](LICENSE).
