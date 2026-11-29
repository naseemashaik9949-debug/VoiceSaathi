
import streamlit as st
import random
import speech_recognition as sr
import streamlit.components.v1 as components
import io
import json

st.set_page_config(
    page_title="VoiceSaathi",
    page_icon="🎤",
    layout="centered"
)

# ---------------- INTERVIEW QUESTIONS ----------------

interview_data = {
    "Data Analyst": {
        "Tell me about yourself.": {
            "keywords": [
                "my name", "btech", "sql", "excel", "python",
                "power bi", "training", "project", "career"
            ],
            "sample": "My name is Naseema. I completed my B.Tech in Electronics and Communication Engineering in 2026. I have learned SQL, Excel, Python and Power BI through my data analytics training. I have also worked on customer churn and retail analysis projects. I am looking for an opportunity to apply my analytical skills and grow as a Data Analyst.",
            "tip": "Mention your education, technical skills, projects and career goal."
        },
        "What is the difference between SQL and Excel?": {
            "keywords": [
                "database", "query", "spreadsheet", "excel",
                "formula", "analysis", "data"
            ],
            "sample": "SQL is used to store, retrieve and manage data in relational databases. Excel is a spreadsheet application used for calculations, data analysis and visualization. SQL is useful for handling large databases, while Excel is useful for smaller datasets and quick analysis.",
            "tip": "Explain the purpose of both tools and give one practical difference."
        },
        "What is a primary key in SQL?": {
            "keywords": [
                "unique", "not null", "identify", "record",
                "row", "duplicate", "table"
            ],
            "sample": "A primary key is a column or combination of columns that uniquely identifies each record in a table. It does not allow duplicate or NULL values. For example, Student_ID can be a primary key in a student table.",
            "tip": "Explain uniqueness, NOT NULL and give a simple table example."
        },
        "How do you handle missing values in a dataset?": {
            "keywords": [
                "missing values", "null", "isnull", "isna",
                "mean", "median", "mode", "drop", "fill",
                "replace", "duplicates", "data types"
            ],
            "sample": "First, I identify missing values using isnull() in Pandas. Then I check how many values are missing. Depending on the data, I either remove the rows or fill missing values using mean, median or mode.",
            "tip": "Explain how you identify missing values and decide whether to remove or fill them."
        }
    },

    "Customer Support": {
        "Tell me about yourself.": {
            "keywords": ["my name", "graduate", "degree", "communication", "skills", "training"],
            "sample": "My name is Naseema. I completed my B.Tech in Electronics and Communication Engineering in 2026. I have good communication skills and enjoy interacting with people. I am interested in customer support because I like helping customers and finding solutions to their problems.",
            "tip": "Mention your education, communication skills and interest in customer service."
        },
        "How would you handle an angry customer?": {
            "keywords": ["listen", "calm", "understand", "apologize", "solution", "resolve"],
            "sample": "First, I would listen patiently without interrupting the customer. I would remain calm, understand the issue and apologize for the inconvenience. Then I would provide the best possible solution.",
            "tip": "Show patience, active listening, empathy and solution-oriented thinking."
        },
        "Why do you want to work in customer support?": {
            "keywords": ["communication", "help", "customer", "learn", "solve", "skills"],
            "sample": "I want to work in customer support because I enjoy communicating with people and helping them solve their problems. This role will also help me improve my communication skills and gain professional experience.",
            "tip": "Connect your communication skills with helping customers."
        },
        "Are you comfortable working in shifts?": {
            "keywords": ["comfortable", "flexible", "shifts", "schedule", "night"],
            "sample": "Yes, I am comfortable working in rotational shifts, including night shifts. I understand that customer support may require flexible working hours, and I am prepared to adapt to the schedule.",
            "tip": "Answer honestly and clearly about your shift flexibility."
        }
    },

    "Software Developer": {
        "Tell me about yourself.": {
            "keywords": ["my name", "graduate", "degree", "python", "programming", "project"],
            "sample": "My name is Naseema. I completed my B.Tech in Electronics and Communication Engineering in 2026. I have learned Python and programming fundamentals. I have also worked on academic projects and I am interested in improving my development skills.",
            "tip": "Mention your education, programming knowledge and projects."
        },
        "What is Python?": {
            "keywords": ["programming language", "high level", "interpreted", "readable", "libraries"],
            "sample": "Python is a high-level, interpreted programming language. It has simple and readable syntax. It is used in web development, automation, data analysis and machine learning.",
            "tip": "Explain what Python is and mention common applications."
        },
        "What is the difference between a list and a tuple?": {
            "keywords": ["mutable", "immutable", "change", "modify", "square brackets", "parentheses"],
            "sample": "A list and a tuple are both used to store multiple elements in Python. A list is mutable, which means we can modify its elements. A tuple is immutable, which means we cannot change its elements after creation.",
            "tip": "Focus on mutability and give a small example."
        },
        "How do you approach solving a coding problem?": {
            "keywords": ["understand", "problem", "steps", "logic", "solution", "test"],
            "sample": "First, I understand the problem and identify the expected output. Then I break it into smaller steps, develop the logic and write the code. Finally, I test the solution with different inputs.",
            "tip": "Explain your approach step by step, including testing."
        }
    },

    "General Interview": {
        "Tell me about yourself.": {
            "keywords": ["my name", "graduate", "degree", "skills", "project", "career"],
            "sample": "My name is Naseema. I completed my B.Tech in Electronics and Communication Engineering in 2026. I have developed technical and communication skills through my education and training. I am looking for an opportunity to start my professional career and learn new things.",
            "tip": "Keep your introduction between 30 and 60 seconds."
        },
        "What are your strengths?": {
            "keywords": ["quick learner", "adaptable", "responsible", "communication", "teamwork"],
            "sample": "My strengths are that I am a quick learner, adaptable and responsible. I manage my time properly and I am comfortable working with a team.",
            "tip": "Mention two or three strengths and support them with examples."
        },
        "Why should we hire you?": {
            "keywords": ["skills", "learn", "dedicated", "adapt", "contribute", "team"],
            "sample": "You should hire me because I am willing to learn, dedicated and adaptable. I have the basic knowledge required for the role, and I am ready to take responsibility and contribute to the team.",
            "tip": "Connect your skills and willingness to learn with the job requirements."
        },
        "Where do you see yourself in five years?": {
            "keywords": ["career", "skills", "experience", "grow", "responsibility", "organization"],
            "sample": "In five years, I see myself as a skilled professional with strong knowledge in my field. I want to gain experience, take on more responsibilities and contribute to the growth of the organization.",
            "tip": "Talk about professional growth and taking on greater responsibilities."
        }
    }
}


# ---------------- ANSWER EVALUATION ----------------

def evaluate_answer(question, answer, role, language):

    if not answer.strip():
        return 0, [], "No answer detected. Please record again."

    if language != "English":
        return None, [], "Your answer was transcribed successfully. Detailed scoring is currently available in English."

    answer = answer.lower()

    criteria = {
        "tell me about yourself": [
            ("Introduces yourself", ["my name", "i am", "myself"]),
            ("Mentions education", ["btech", "b.tech", "bachelor", "graduation", "degree", "engineering"]),
            ("Mentions technical skills", ["sql", "excel", "python", "power bi"]),
            ("Mentions training", ["training", "qspiders", "course"]),
            ("Mentions projects", ["project", "customer churn", "retail"]),
            ("Mentions career goal", ["opportunity", "career", "data analyst", "grow", "contribute"])
        ],
        "missing values": [
            ("Identifies missing values", ["missing values", "null values", "isnull", "isna"]),
            ("Checks data quality", ["data types", "duplicates", "duplicate", "data cleaning"]),
            ("Measures missing data", ["percentage", "count", "proportion"]),
            ("Removes missing values", ["drop", "remove", "delete"]),
            ("Fills missing values", ["fill", "replace", "impute"]),
            ("Uses statistical methods", ["mean", "median", "mode"])
        ],
        "primary key": [
            ("Explains uniqueness", ["unique", "identify", "identifies"]),
            ("Mentions NOT NULL", ["not null", "cannot be null"]),
            ("Prevents duplicates", ["duplicate", "duplicates"]),
            ("Identifies a record", ["record", "row", "table"]),
            ("Gives an example", ["student_id", "employee_id", "example"])
        ],
        "sql and excel": [
            ("Understands SQL databases", ["database", "query", "sql"]),
            ("Understands Excel", ["spreadsheet", "excel", "worksheet"]),
            ("Explains data analysis", ["analysis", "analyze", "calculations"]),
            ("Mentions formulas", ["formula", "function", "pivot"])
        ],
        "angry customer": [
            ("Listens to the customer", ["listen", "listening"]),
            ("Stays calm", ["calm", "patient", "patience"]),
            ("Understands the issue", ["understand", "issue", "problem"]),
            ("Shows empathy", ["apologize", "sorry", "empathy"]),
            ("Provides a solution", ["solution", "resolve", "help"])
        ],
        "python": [
            ("Identifies Python as a language", ["programming language", "language"]),
            ("Mentions simplicity", ["simple", "readable", "easy"]),
            ("Mentions applications", ["automation", "data analysis", "development"]),
            ("Mentions libraries", ["libraries", "pandas", "numpy"])
        ],
        "strengths": [
            ("Mentions personal strengths", ["quick learner", "adaptable", "responsible"]),
            ("Mentions communication or teamwork", ["communication", "teamwork", "team"]),
            ("Mentions time management", ["time management", "manage time"]),
            ("Gives an example", ["example", "experience"])
        ],
        "why should we hire": [
            ("Mentions relevant skills", ["skills", "knowledge", "technical"]),
            ("Shows willingness to learn", ["learn", "learning", "improve"]),
            ("Shows dedication", ["dedicated", "hardworking", "responsible"]),
            ("Explains contribution", ["contribute", "team", "organization"])
        ]
    }

    question_lower = question.lower()
    selected_criteria = []

    for topic, groups in criteria.items():
        if topic in question_lower:
            selected_criteria = groups
            break

    matched = []

    for label, phrases in selected_criteria:
        if any(phrase in answer for phrase in phrases):
            matched.append(label)

    score = 2 + min(len(matched), 6)

    word_count = len(answer.split())

    if word_count >= 25:
        score += 2
    elif word_count >= 12:
        score += 1

    score = min(score, 10)

    if score >= 8:
        feedback = "Excellent answer! You covered most of the important points."
    elif score >= 5:
        feedback = "Good attempt! You included some relevant points. Add more details to improve."
    else:
        feedback = "Keep practising. Try to include more relevant points and explain them clearly."

    return score, matched, feedback


# ---------------- MAIN APPLICATION ----------------

st.title("🎤 VoiceSaathi")
st.subheader("Speak Your Way to a Job")

st.write(
    "Practise job interviews by speaking in your preferred language. "
    "Build confidence one answer at a time!"
)

st.divider()

name = st.text_input("What should we call you?")

language = st.selectbox(
    "Choose your language",
    ["English", "Hindi", "Telugu"]
)

role = st.selectbox(
    "Choose the job you are preparing for",
    ["Data Analyst", "Customer Support", "Software Developer", "General Interview"]
)

if "question_id" not in st.session_state:
    st.session_state.question_id = 0

if st.button("Start Interview Practice"):

    if not name.strip():
        st.warning("Please enter your name first.")
    else:
        st.session_state.question = random.choice(
            list(interview_data[role].keys())
        )
        st.session_state.selected_role = role
        st.session_state.started = True
        st.session_state.question_id += 1
        st.rerun()


if st.session_state.get("started", False):

    st.success(f"All the best, {name}!")

    question = st.session_state.question
    current_role = st.session_state.selected_role

    st.subheader("Your Interview Question")
    st.write(question)

    # ---------------- HEAR QUESTION FEATURE ----------------

    question_json = json.dumps(question)

    components.html(
        f"""
        <button onclick="speakQuestion()"
        style="
            background-color:#2563eb;
            color:white;
            border:none;
            padding:12px 20px;
            border-radius:8px;
            font-size:16px;
            cursor:pointer;">
            🔊 Hear Question
        </button>

        <script>
        function speakQuestion() {{
            window.parent.speechSynthesis.cancel();

            const message = new SpeechSynthesisUtterance({question_json});
            message.lang = "en-IN";
            message.rate = 0.9;

            window.parent.speechSynthesis.speak(message);
        }}
        </script>
        """,
        height=65
    )

    st.info("Speak your answer using the microphone below.")

    audio = st.audio_input(
        "🎤 Record your answer",
        key=f"answer_{st.session_state.question_id}"
    )

    if audio:

        st.audio(audio)

        st.success("Your voice recording has been captured!")

        language_codes = {
            "English": "en-IN",
            "Hindi": "hi-IN",
            "Telugu": "te-IN"
        }

        recognizer = sr.Recognizer()

        try:

            with sr.AudioFile(io.BytesIO(audio.getvalue())) as source:
                recorded_audio = recognizer.record(source)

            with st.spinner("Converting your speech into text..."):

                transcript = recognizer.recognize_google(
                    recorded_audio,
                    language=language_codes[language]
                )

            st.subheader("Your Answer")
            st.write(transcript)

            score, matched, feedback = evaluate_answer(
                question, transcript, current_role, language
            )

            st.subheader("📊 Your Interview Feedback")

            if score is not None:
                st.metric("Answer Score", f"{score}/10")

                if matched:
                    st.write("**Important points identified:**")
                    st.write(", ".join(matched))

            st.write(feedback)

            st.write("**How to improve:**")
            st.write(interview_data[current_role][question]["tip"])

            with st.expander("View a sample interview answer"):
                st.write(interview_data[current_role][question]["sample"])

        except sr.UnknownValueError:

            st.warning(
                "Sorry, I could not understand your speech. Please record again."
            )

        except sr.RequestError:

            st.error(
                "Speech recognition needs an internet connection. Please try again."
            )

    if st.button("Ask Another Question"):

        st.session_state.question = random.choice(
            list(interview_data[current_role].keys())
        )

        st.session_state.question_id += 1
        st.rerun()


st.divider()

st.caption(
    "VoiceSaathi | Helping students prepare for better opportunities"
)
