# All the content of the website lives here.
# Edit this file, then run:  python build.py
# and index.html will be regenerated.

NAME = "Suhas Dhande"
TAGLINE = "BS Computer Science & Data Analytics @ IIT Patna"
INTRO = (
    "I build practical things with Python - web apps, data tools and small "
    "automations. Currently strengthening my DSA and learning machine learning."
)
PHOTO = "assets/photo.png"
RESUME_PDF = "assets/resume.pdf"   # put your resume PDF here

LINKS = {
    "GitHub": "https://github.com/suhasdhande04",
    "LinkedIn": "https://www.linkedin.com/in/suhas-dhande-94085722b",
    "YouTube": "https://www.youtube.com/@GeniusChronicles04",
    "Email": "mailto:suhasdhande820@gmail.com",
}

ABOUT = [
    "I'm a BS student in Computer Science and Data Analytics at IIT Patna. I like "
    "taking an idea from a rough sketch to something people can actually use.",
    "Outside code, I run Genius Chronicles, a YouTube documentary channel with 16K+ subscribers. "
    "Most of my work is in Python: Flask for web apps, pandas and Matplotlib "
    "for data, and libraries like Whisper and MoviePy for automation. I'm "
    "looking for internships and entry-level roles in software development and data.",
]

STATS = [
    ("4", "Projects built"),
    ("16K+", "YouTube subscribers"),
    ("1.9M+", "Video views"),
]

SKILLS = {
    "Languages": ["Python", "SQL", "HTML", "CSS", "JavaScript"],
    "Web": ["Flask", "Jinja templates", "SQLite", "GitHub Pages"],
    "Data": ["pandas", "NumPy", "Matplotlib", "Data Analysis"],
    "Tools": ["Git", "GitHub", "VS Code", "Jupyter"],
}

PROJECTS = [
    {
        "title": "Genius Chronicles",
        "subtitle": "YouTube documentary channel - founder & creator",
        "tags": ["Research", "Scripting", "Video Production", "Analytics"],
        "points": [
            "Marathi and Hindi documentaries on Indian history, science and engineering.",
            "Grew from zero to 16K+ subscribers and 1.9M+ views since Nov 2023 across 249 videos.",
            "Top videos: Koyna Dam (390K views), Indira Gandhi (230K), Emperor Ashoka (209K).",
        ],
        "links": {"Channel": "https://www.youtube.com/@GeniusChronicles04"},
    },
    {
        "title": "Bridge Care",
        "subtitle": "Hospital Management System - team capstone",
        "tags": ["Flask", "SQLite", "pandas", "Matplotlib"],
        "points": [
            "Role-based app for patients, doctors and lab technicians.",
            "Built the analytics engine: a pandas lab queue that estimates each "
            "patient's wait time from live test start times.",
            "Symptom-to-specialist matching and recovery graphs served from Flask.",
        ],
        "links": {"Code": "https://github.com/suhasdhande04/Bridge-Care-Actual-Project"},
    },
    {
        "title": "Auto Video Creator",
        "subtitle": "Speech-synced text videos",
        "tags": ["Python", "Whisper", "MoviePy", "Pillow"],
        "points": [
            "Turns a voice recording and its script into a 1080p video where text "
            "appears word by word in sync with the speech.",
            "Whisper word timestamps + fuzzy matching (difflib) keep timing accurate "
            "even when a word is misheard.",
        ],
        "links": {},
    },
    {
        "title": "Expense Tracker",
        "subtitle": "Personal finance web app",
        "tags": ["Flask", "SQLite", "Chart.js"],
        "points": [
            "Log expenses, filter by month and see category-wise spending charts.",
            "SQL GROUP BY aggregations and parameterised queries.",
        ],
        "links": {"Code": "https://github.com/suhasdhande04/expense-tracker"},
    },
    {
        "title": "Sorting Visualizer",
        "subtitle": "Algorithms, animated",
        "tags": ["JavaScript", "HTML", "CSS"],
        "points": [
            "Step-by-step animation of 5 sorting algorithms with live comparison counts.",
        ],
        "links": {
            "Live": "https://suhasdhande04.github.io/sorting-visualizer/",
            "Code": "https://github.com/suhasdhande04/sorting-visualizer",
        },
    },
]

EDUCATION = [
    {
        "place": "Indian Institute of Technology Patna",
        "degree": "BS, Computer Science and Data Analytics",
        "years": "Aug 2025 - Present (3rd semester)",
    },
]
