
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
from io import BytesIO
from datetime import date
from reportlab.pdfgen import canvas


from roadmap import show_roadmap
from resources import show_resources
from database import save_result, register_user, authenticate_user


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🎓",
    layout="centered"
)


# --------------------------------------------------
# COMMON FONT AND COLOUR THEME
# --------------------------------------------------

def apply_theme():

    st.markdown("""
    <style>

    .stApp {
        background:
            radial-gradient(circle at 15% 20%, #087e8b 0%, transparent 40%),
            radial-gradient(circle at 85% 80%, #174a70 0%, transparent 40%),
            linear-gradient(135deg, #061629, #102b46, #071b2e) !important;
        background-attachment: fixed;
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    h1, .stApp h1 {
        color: #38d9c5 !important;
        font-size: 42px !important;
        font-weight: 800 !important;
    }

    h2, .stApp h2 {
        color: #38d9c5 !important;
        font-size: 34px !important;
        font-weight: 750 !important;
    }

    h3, .stApp h3 {
        color: #70cfff !important;
        font-size: 27px !important;
        font-weight: 700 !important;
    }

    .stMarkdown p,
    .stMarkdown li,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stText"] p,
    .stCaption,
    .stApp p {
        color: #c5d9eb !important;
        font-size: 20px !important;
        line-height: 1.6 !important;
    }

    .stApp label,
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    .stApp [data-testid="stMarkdownContainer"] strong {
        color: #70cfff !important;
        font-size: 19px !important;
        font-weight: 600 !important;
    }

    .stApp input,
    .stApp textarea {
        background-color: #102b46 !important;
        color: #c5e8ff !important;
        font-size: 19px !important;
        min-height: 45px !important;
    }

    [data-baseweb="select"] {
        font-size: 19px !important;
    }

    [data-baseweb="select"] > div {
        background-color: #102b46 !important;
        border: 1px solid #38bfc5 !important;
        min-height: 48px !important;
    }

    [data-baseweb="select"] span {
        color: #c5e8ff !important;
        font-size: 18px !important;
    }

    [data-testid="stRadio"] label,
    [data-testid="stCheckbox"] label {
        color: #c5d9eb !important;
        font-size: 19px !important;
    }

    [data-testid="stRadio"] p,
    [data-testid="stCheckbox"] p {
        color: #c5d9eb !important;
        font-size: 19px !important;
    }

    .stButton button,
    .stDownloadButton button,
    .stFormSubmitButton button {
        background-color: #38d9c5 !important;
        color: #061629 !important;
        border: 2px solid #38d9c5 !important;
        border-radius: 12px !important;
        font-size: 19px !important;
        font-weight: 800 !important;
        min-height: 52px !important;
        padding: 12px 25px !important;
    }

    .stButton button:hover,
    .stDownloadButton button:hover,
    .stFormSubmitButton button:hover {
        background-color: #70cfff !important;
        color: #061629 !important;
        border-color: #f5c451 !important;
    }

    [data-baseweb="tab"] {
        color: #70cfff !important;
        font-size: 19px !important;
    }

    [data-testid="stExpander"] {
        background: rgba(17, 67, 88, 0.45) !important;
        border: 1px solid #267c91 !important;
        border-radius: 12px !important;
    }

    [data-testid="stExpander"] summary {
        color: #70cfff !important;
        font-size: 19px !important;
    }

    [data-testid="stSidebar"] {
        background-color: #0a2238 !important;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: #b9e5f5 !important;
        font-size: 18px !important;
    }

    [data-testid="stProgressBar"] > div > div {
        background-color: #38d9c5 !important;
    }

    [data-testid="stAlert"] p {
        font-size: 18px !important;
    }

    [data-testid="stForm"] {
        background: rgba(17, 67, 88, 0.45) !important;
        padding: 25px !important;
        border-radius: 18px !important;
        border: 1px solid #267c91 !important;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #267c91 !important;
        border-radius: 10px !important;
    }

    </style>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# LOGIN AND REGISTRATION
# --------------------------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    apply_theme()

    logo_path = Path(__file__).parent / "logo.png.png"

    if logo_path.exists():
        col1, col2, col3 = st.columns([1, 3, 1])
        with col2:
            st.image(str(logo_path), width=350)

    st.title("🎓 CareerCompass AI")
    st.subheader("Student Login")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")

            submit = st.form_submit_button("Login")

            if submit:
                student = authenticate_user(username, password)

                if student:
                    st.session_state.logged_in = True
                    st.session_state.logged_in_name = student
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

    with tab2:
        with st.form("register_form"):
            new_name = st.text_input("Full Name")
            new_username = st.text_input("Create Username")
            new_password = st.text_input("Create Password", type="password")
            confirm = st.text_input("Confirm Password", type="password")

            submit = st.form_submit_button("Register")

            if submit:
                if new_password != confirm:
                    st.error("Passwords do not match.")
                else:
                    success, message = register_user(
                        new_name,
                        new_username,
                        new_password
                    )

                    if success:
                        st.success(message + " Please login.")
                    else:
                        st.error(message)

    st.stop()


# --------------------------------------------------
# DASHBOARD THEME AND SESSION STATE
# --------------------------------------------------

apply_theme()

if "aptitude_completed" not in st.session_state:
    st.session_state.aptitude_completed = False

if "aptitude_score" not in st.session_state:
    st.session_state.aptitude_score = 0

if "speaking_completed" not in st.session_state:
    st.session_state.speaking_completed = False

if "speaking_answer_count" not in st.session_state:
    st.session_state.speaking_answer_count = 0


# --------------------------------------------------
# LOGOUT
# --------------------------------------------------

st.sidebar.success(
    f"Welcome, {st.session_state.logged_in_name}!"
)

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.logged_in_name = ""
    st.rerun()


# --------------------------------------------------
# LOAD CAREER DATABASE
# --------------------------------------------------

DATA_FILE = Path(__file__).parent / "data" / "careers.csv"

if not DATA_FILE.exists():
    st.error("careers.csv was not found in the data folder.")
    st.stop()

career_data = pd.read_csv(DATA_FILE)
career_data.columns = career_data.columns.str.strip()

required = [
    "Career",
    "Qualification",
    "Skills",
    "Learning",
    "Job Opportunities"
]

if any(column not in career_data.columns for column in required):
    st.error("Please check the column names in careers.csv.")
    st.stop()

career_data = career_data.dropna(subset=["Career"])
career_data["Career"] = career_data["Career"].astype(str).str.strip()
career_data = career_data[career_data["Career"] != ""]

if "career_result" not in st.session_state:
    st.session_state.career_result = None


# --------------------------------------------------
# MAIN DASHBOARD HEADER
# --------------------------------------------------

st.markdown("""
<div style="
background:linear-gradient(135deg,#087e8b,#123f65,#b58a27);
padding:30px;
border-radius:18px;
text-align:center;">
<h1 style="color:#c5e8ff !important; font-size:42px !important;">
Welcome to CareerCompass AI 🚀
</h1>
<p style="color:#c5e8ff !important; font-size:21px !important;">
Discover your strengths, explore career paths, and build your future.
</p>
</div>
""", unsafe_allow_html=True)

st.title("🎓 AI Career Guidance")
st.write("Find career options based on your interests and skills.")
st.divider()


# --------------------------------------------------
# STUDENT PROFILE
# --------------------------------------------------

name = st.text_input("👤 Enter your name")

education = st.selectbox(
    "🎓 What is your current educational qualification?",
    [
        "Select qualification",
        "10th Pass",
        "12th Pass",
        "Diploma",
        "Currently pursuing Degree",
        "Graduate",
        "Postgraduate"
    ]
)

interest = st.selectbox(
    "💡 What are you interested in?",
    [
        "Select an interest",
        "Technology",
        "Cybersecurity",
        "Business",
        "Teaching",
        "Design",
        "Healthcare",
        "Finance",
        "Law",
        "Media",
        "Science",
        "Hospitality",
        "Government"
    ]
)

skill = st.selectbox(
    "⭐ What is your strongest skill?",
    [
        "Select a skill",
        "Communication",
        "Problem Solving",
        "Creativity",
        "Leadership",
        "Technical Skills"
    ]
)

work = st.selectbox(
    "💼 What type of work do you prefer?",
    [
        "Select work preference",
        "Work from home",
        "Office work",
        "Hybrid work"
    ]
)


# --------------------------------------------------
# CAREER ASSESSMENT
# --------------------------------------------------

st.subheader("🧠 Career Assessment")

q1 = st.radio(
    "1. Which activity do you enjoy most?",
    [
        "Solving problems",
        "Helping people",
        "Creating designs and visuals",
        "Managing and organizing things",
        "Researching and discovering new things"
    ]
)

q2 = st.radio(
    "2. Which subject interests you most?",
    [
        "Computer Science",
        "Healthcare and Biology",
        "Business and Management",
        "Finance and Accounting",
        "Law and Society",
        "Arts and Design",
        "Teaching and Education",
        "Science and Research",
        "Media and Communication",
        "Hospitality and Tourism"
    ]
)

q3 = st.radio(
    "3. What type of task do you prefer?",
    [
        "Working with computers",
        "Working with people",
        "Creating new ideas",
        "Planning and managing",
        "Investigating and researching"
    ]
)

q4 = st.radio(
    "4. What is your strongest ability?",
    [
        "Communication",
        "Creativity",
        "Problem Solving",
        "Leadership",
        "Analytical Thinking",
        "Organization"
    ]
)

q5 = st.radio(
    "5. What kind of work would you enjoy?",
    [
        "Solving technical challenges",
        "Helping and caring for people",
        "Designing and creating content",
        "Managing businesses and finances",
        "Teaching and guiding others",
        "Researching and investigating"
    ]
)

q6 = st.radio(
    "6. Which work environment do you prefer?",
    [
        "Office",
        "Work from home",
        "Hybrid",
        "Hospital or laboratory",
        "School or college",
        "Outdoor or field work"
    ]
)


# --------------------------------------------------
# RECOMMENDATION KEYWORDS
# --------------------------------------------------

interest_keywords = {
    "Technology": ["computer", "software", "web", "it support", "programming", "testing", "ui/ux", "network", "technical"],
    "Cybersecurity": ["cybersecurity", "security", "cyber forensics", "digital forensics", "network security", "cybercrime"],
    "Business": ["business", "marketing", "management", "human resources", "hr executive", "business analyst", "administrative assistant"],
    "Teaching": ["teacher", "tutor", "lecturer"],
    "Design": ["design", "graphic", "photography", "ui/ux", "web designer"],
    "Healthcare": ["healthcare", "medical", "health information", "hospital", "medical coder"],
    "Finance": ["finance", "account", "bank", "banking"],
    # Law is intentionally limited to legal careers. Police and cyber-forensics roles
    # belong to government/law-enforcement and cybersecurity, not legal practice.
    "Law": ["legal assistant", "paralegal", "lawyer", "legal research", "law clerk"],
    "Media": ["journalist", "content writer", "photographer", "media"],
    "Science": ["science", "research", "laboratory", "lab", "health information"],
    "Hospitality": ["hotel", "hospitality", "tourism", "event"],
    "Government": ["government", "civil services", "public sector", "police", "revenue", "administrative assistant"]
}


def _education_level(value):
    value = str(value).lower()
    if "postgraduate" in value:
        return 4
    if "graduate" in value:
        return 3
    if "pursuing degree" in value:
        return 2
    if "diploma" in value:
        return 2
    if "12th" in value:
        return 1
    if "10th" in value:
        return 0
    return 0


def _qualification_score(education_value, qualification_text):
    current = _education_level(education_value)
    required_text = str(qualification_text).lower()

    # Prefer roles that accept the student's current qualification.
    if "12th pass" in required_text and current >= 1:
        return 12
    if "any degree" in required_text or "recognized degree" in required_text or "graduation" in required_text:
        return 8 if current >= 3 else -12
    if "postgraduate" in required_text or "postgraduate degree" in required_text:
        return 8 if current >= 4 else -18
    if "ll.b" in required_text or "law degree" in required_text:
        return 8 if current >= 3 else -18
    if "degree" in required_text or "bca" in required_text or "b.sc" in required_text or "bba" in required_text or "b.com" in required_text:
        return 6 if current >= 3 else -8
    return 0


# --------------------------------------------------
# RECOMMENDATION ENGINE
# --------------------------------------------------

def calculate_recommendations():
    results = []
    keywords = interest_keywords.get(interest, [])

    subject_keywords = {
        "Computer Science": ["computer", "software", "web", "cyber", "technology", "network"],
        "Healthcare and Biology": ["health", "medical", "hospital", "clinical"],
        "Business and Management": ["business", "management", "marketing", "hr"],
        "Finance and Accounting": ["finance", "account", "bank", "financial"],
        "Law and Society": ["legal", "lawyer", "paralegal", "law clerk"],
        "Arts and Design": ["design", "graphic", "photography", "visual"],
        "Teaching and Education": ["teacher", "tutor", "lecturer", "education"],
        "Science and Research": ["research", "science", "laboratory", "forensic"],
        "Media and Communication": ["media", "communication", "writing", "journalist"],
        "Hospitality and Tourism": ["hotel", "hospitality", "tourism", "event"]
    }

    task_keywords = {
        "Solving technical challenges": ["cyber", "security", "software", "computer", "technical"],
        "Helping and caring for people": ["health", "medical", "teacher", "care"],
        "Designing and creating content": ["design", "content", "writing", "photography", "media"],
        "Managing businesses and finances": ["business", "finance", "marketing", "account", "management"],
        "Teaching and guiding others": ["teacher", "tutor", "lecturer", "education"],
        "Researching and investigating": ["research", "investigation", "science", "legal", "forensic"]
    }

    # Keep recommendations relevant to the selected interest. Government
    # recommendations must be public-service/recruitment roles, not unrelated
    # IT or private-sector careers whose descriptions happen to mention police.
    government_career_allowlist = {
        "government administrative assistant",
        "civil services officer",
        "public sector bank officer",
        "revenue officer",
        "police sub-inspector",
        "government clerk",
        "junior assistant",
        "village accountant",
        "data entry operator",
    }

    for _, row in career_data.iterrows():
        career = str(row["Career"])
        if interest == "Government" and career.strip().lower() not in government_career_allowlist:
            continue
        qualification = str(row["Qualification"])
        skills = str(row["Skills"])
        learning = str(row["Learning"])
        jobs = str(row["Job Opportunities"])
        career_text = (career + " " + learning + " " + jobs).lower()
        skills_text = skills.lower()

        matched_keywords = [word for word in keywords if word in career_text]
        if not matched_keywords:
            continue

        score = 35
        score += min((len(matched_keywords) - 1) * 4, 12)

        # Match the student's strongest skill and assessment ability.
        skill_terms = [part.strip().lower() for part in skills.split(";")]
        profile_skill = skill.lower()
        assessment_skill = q4.lower()
        if any(profile_skill in term or term in profile_skill for term in skill_terms):
            score += 12
        if any(assessment_skill in term or term in assessment_skill for term in skill_terms):
            score += 8

        if any(word in career_text for word in subject_keywords.get(q2, [])):
            score += 10
        if any(word in career_text for word in task_keywords.get(q5, [])):
            score += 8

        jobs_lower = jobs.lower()
        if (
            (work == "Work from home" and any(word in jobs_lower for word in ["remote", "work from home", "freelance", "online"]))
            or (work == "Office work" and any(word in jobs_lower for word in ["office", "companies", "banks", "government", "firms", "departments"]))
            or (work == "Hybrid work" and any(word in jobs_lower for word in ["companies", "hybrid", "it companies"]))
        ):
            score += 5

        score += _qualification_score(education, qualification)
        results.append((career, max(5, min(score, 100))))

    results.sort(key=lambda item: item[1], reverse=True)
    return results[:5]


# --------------------------------------------------
# GENERATE CAREER GUIDANCE
# --------------------------------------------------

if st.button("🔍 Get Career Guidance", type="primary"):

    if (
        not name.strip()
        or education == "Select qualification"
        or interest == "Select an interest"
        or skill == "Select a skill"
        or work == "Select work preference"
    ):
        st.warning("Please complete all profile fields.")

    else:

        assessment_score = 12
        recommendations = calculate_recommendations()

        st.session_state.career_result = {
            "name": name.strip(),
            "education": education,
            "interest": interest,
            "skill": skill,
            "work": work,
            "score": assessment_score,
            "q1": q1,
            "q2": q2,
            "q3": q3,
            "q4": q4,
            "q5": q5,
            "q6": q6,
            "recommendations": recommendations
        }

        try:
            save_result(
                name.strip(),
                interest,
                skill,
                work,
                assessment_score
            )
        except Exception as error:
            st.warning(f"Database saving issue: {error}")


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

result = st.session_state.career_result

if result:

    st.success(
        f"Hello {result['name']}! Here are your career options."
    )

    st.subheader("👤 Your Career Profile")

    st.write("**Name:**", result["name"])
    st.write("**Educational Qualification:**", result["education"])
    st.write("**Interest:**", result["interest"])
    st.write("**Strongest Skill:**", result["skill"])
    st.write("**Work Preference:**", result["work"])
    st.write("**Assessment Score:**", result["score"])

    recommendations = result["recommendations"]
    careers = [item[0] for item in recommendations]

    st.subheader("🎯 Recommended Career Options")

    if recommendations:
        for career, match in recommendations:
            st.write(f"✅ **{career}** — {match}% Match")
            st.progress(match)
    else:
        st.warning(
            "No matching careers were found for this interest. "
            "Please add relevant careers to careers.csv."
        )

    if careers:

        st.subheader("📚 Career Details")

        for career in careers:

            row = career_data[
                career_data["Career"] == career
            ].iloc[0]

            st.markdown(f"### 💼 {career}")
            st.write("🎓 **Qualification:**", row["Qualification"])
            st.write("🛠️ **Skills:**", row["Skills"])
            st.write("📖 **What to Learn:**", row["Learning"])
            st.write("🏢 **Job Opportunities:**", row["Job Opportunities"])
            st.divider()

        selected_career = careers[0]

        st.subheader(f"🛣️ Career Roadmap — {selected_career}")

        try:
            show_roadmap(selected_career)
        except Exception as error:
            st.warning(f"Roadmap unavailable: {error}")

        st.subheader(f"📚 Learning Resources — {selected_career}")

        try:
            show_resources(selected_career)
        except Exception as error:
            st.warning(f"Resources unavailable: {error}")

        st.subheader("🔍 Skill Gap Analysis")

        row = career_data[
            career_data["Career"] == selected_career
        ].iloc[0]

        required_skills = [
            item.strip()
            for item in str(row["Skills"]).split(";")
        ]

        for item in required_skills:

            if item.lower() in result["skill"].lower():
                st.success(f"✅ {item}")
            else:
                st.warning(f"⚠️ {item} — needs improvement")

    # --------------------------------------------------
    # SKILL GRAPH
    # --------------------------------------------------

    st.subheader("📊 Skill Graph")

    skill_scores = {
        "Communication": 70,
        "Creativity": 65,
        "Problem Solving": 75,
        "Research": 60,
        "Analytical Thinking": 70
    }

    skill_scores[result["skill"]] = 85

    # Use an explicit Skill/Score table and a fixed 0-100 axis.
    # This prevents Streamlit from treating score values as chart labels.
    skill_graph_data = pd.DataFrame(
        list(skill_scores.items()),
        columns=["Skill", "Score"]
    )

    skill_graph_spec = {
        "mark": {"type": "bar", "cornerRadiusEnd": 5},
        "encoding": {
            "x": {
                "field": "Skill",
                "type": "nominal",
                "sort": "-y",
                "axis": {"title": "Skills", "labelAngle": -25}
            },
            "y": {
                "field": "Score",
                "type": "quantitative",
                "scale": {"domain": [0, 100]},
                "axis": {"title": "Score", "values": [0, 20, 40, 60, 80, 100]}
            },
            "tooltip": [
                {"field": "Skill", "type": "nominal"},
                {"field": "Score", "type": "quantitative"}
            ]
        }
    }

    st.vega_lite_chart(
        skill_graph_data,
        skill_graph_spec,
        use_container_width=True
    )


    # --------------------------------------------------
    # APTITUDE ASSESSMENT
    # --------------------------------------------------

    st.divider()
    st.subheader("🧮 Aptitude Assessment")

    st.write(
        "Answer these five multiple-choice questions "
        "to check your aptitude skills."
    )

    aptitude_questions = [
        ("1. What is 15% of 200?", ["20", "25", "30", "35"], "30"),
        ("2. Find the next number: 2, 4, 8, 16, __", ["18", "24", "30", "32"], "32"),
        ("3. If 5 pens cost ₹50, what is the cost of 8 pens?", ["₹60", "₹70", "₹80", "₹90"], "₹80"),
        ("4. Choose the odd one out.", ["Apple", "Mango", "Carrot", "Banana"], "Carrot"),
        ("5. A train travels 60 km in 1 hour. How far will it travel in 3 hours?", ["120 km", "150 km", "180 km", "200 km"], "180 km"),
    ]

    with st.form("aptitude_assessment_form"):

        aptitude_answers = []

        for i, (question, options, answer) in enumerate(aptitude_questions):
            aptitude_answers.append(
                st.radio(question, options, key=f"aptitude_q_{i}")
            )

        aptitude_submitted = st.form_submit_button(
            "Submit Aptitude Assessment"
        )

    if aptitude_submitted:

        aptitude_score = sum(
            selected == question_data[2]
            for selected, question_data in zip(
                aptitude_answers,
                aptitude_questions
            )
        )

        st.session_state.aptitude_completed = True
        st.session_state.aptitude_score = aptitude_score

        st.success(
            f"Aptitude assessment completed! "
            f"Your score is {aptitude_score}/5."
        )

        if aptitude_score >= 4:
            st.info("Great work! Your aptitude skills are strong.")
        elif aptitude_score >= 2:
            st.info("Good attempt. Practise more to improve your aptitude skills.")
        else:
            st.info("Keep practising basic aptitude questions. You can improve!")

    if st.session_state.get("aptitude_completed", False):
        st.caption(
            f"Latest aptitude score: "
            f"{st.session_state.get('aptitude_score', 0)}/5"
        )
    else:
        st.caption(
            "Aptitude status: Pending — submit the assessment to mark it completed."
        )


    # --------------------------------------------------
    # PUBLIC SPEAKING ASSESSMENT
    # --------------------------------------------------

    st.subheader("🎤 Public Speaking Practice")

    st.write(
        "Write a short response to each prompt. "
        "This activity checks completion and gives basic writing feedback; "
        "it does not analyse audio or pronunciation."
    )

    speaking_prompts = [
        "Introduce yourself and describe one of your strengths.",
        "Why is communication important in the workplace?",
        "Describe your dream career and explain why you are interested in it.",
    ]

    with st.form("speaking_assessment_form"):

        speaking_answers = []

        for i, prompt in enumerate(speaking_prompts):
            speaking_answers.append(
                st.text_area(
                    prompt,
                    key=f"speaking_q_{i}",
                    height=90
                )
            )

        speaking_submitted = st.form_submit_button(
            "Submit Speaking Practice"
        )

    if speaking_submitted:

        answered_count = sum(
            bool(answer.strip()) for answer in speaking_answers
        )

        if answered_count == len(speaking_prompts):

            st.session_state.speaking_completed = True
            st.session_state.speaking_answer_count = answered_count

            total_words = sum(
                len(answer.split()) for answer in speaking_answers
            )

            st.success("Speaking practice completed!")

            if total_words >= 60:
                st.info(
                    "Good effort! Your answers have enough detail. "
                    "Practise speaking them aloud with clear pronunciation and confidence."
                )
            else:
                st.info(
                    "All prompts are answered. Try adding more details "
                    "and practise speaking your answers aloud."
                )

        else:

            st.session_state.speaking_completed = False
            st.session_state.speaking_answer_count = answered_count

            st.warning(
                "Please answer all three speaking prompts before submitting."
            )

    if st.session_state.get("speaking_completed", False):
        st.caption("Speaking practice: completed (3/3 prompts)")


    # --------------------------------------------------
    # PROGRESS TRACKER - UPDATED
    # --------------------------------------------------

    st.divider()
    st.subheader("📈 Progress Tracker")

    st.write(
        "Complete the learning activities and tick each box below."
    )

    learning_activities = [
        "Communication Skills",
        "Computer Fundamentals",
        "Excel and Data Skills",
        "Career-specific Online Course",
        "Practical Project or Internship"
    ]

    completed = []

    for index, activity in enumerate(learning_activities):

        is_done = st.checkbox(
            activity,
            key=f"learning_activity_{index}"
        )

        if is_done:
            completed.append(activity)

    learning_completed = len(completed) == 5

    aptitude_completed = st.session_state.get(
        "aptitude_completed", False
    )

    speaking_completed = st.session_state.get(
        "speaking_completed", False
    )

    # Learning activities = 70%
    # Aptitude assessment = 15%
    # Speaking practice = 15%

    learning_progress = round(
        (len(completed) / 5) * 70
    )

    aptitude_progress = 15 if aptitude_completed else 0

    speaking_progress = 15 if speaking_completed else 0

    progress = min(
        100,
        learning_progress + aptitude_progress + speaking_progress
    )

    st.progress(progress / 100)

    st.write(f"### Current Learning Progress: {progress}%")

    st.caption(
        f"Learning activities: {len(completed)}/5 | "
        f"Aptitude: {'Completed' if aptitude_completed else 'Pending'} | "
        f"Speaking: {'Completed' if speaking_completed else 'Pending'}"
    )

    if learning_completed:
        st.success("All five learning activities completed!")
    else:
        st.info(
            f"{5 - len(completed)} learning activities remaining."
        )


    # --------------------------------------------------
    # COMPLETION CERTIFICATE - UPDATED
    # --------------------------------------------------

    st.subheader("🏅 Completion Certificate")

    certificate_unlocked = (
        learning_completed
        and aptitude_completed
        and speaking_completed
    )

    if certificate_unlocked:

        certificate_buffer = BytesIO()

        certificate_pdf = canvas.Canvas(
            certificate_buffer,
            pagesize=(842, 595)
        )

        certificate_pdf.setTitle(
            "CareerCompass AI Certificate"
        )

        # Certificate background
        certificate_pdf.setFillColorRGB(0.96, 0.98, 1.00)
        certificate_pdf.rect(
            0, 0, 842, 595,
            fill=1,
            stroke=0
        )

        # Outer and inner borders
        certificate_pdf.setStrokeColorRGB(0.05, 0.45, 0.55)
        certificate_pdf.setLineWidth(5)
        certificate_pdf.roundRect(
            25, 25, 792, 545, 18,
            fill=0,
            stroke=1
        )

        certificate_pdf.setStrokeColorRGB(0.78, 0.58, 0.18)
        certificate_pdf.setLineWidth(1.5)
        certificate_pdf.roundRect(
            38, 38, 766, 519, 14,
            fill=0,
            stroke=1
        )

        # Main heading
        certificate_pdf.setFillColorRGB(0.04, 0.25, 0.38)
        certificate_pdf.setFont("Helvetica-Bold", 30)
        certificate_pdf.drawCentredString(
            421, 475,
            "CERTIFICATE OF COMPLETION"
        )

        certificate_pdf.setFillColorRGB(0.05, 0.45, 0.55)
        certificate_pdf.setFont("Helvetica-Bold", 17)
        certificate_pdf.drawCentredString(
            421, 435,
            "CAREERCOMPASS AI"
        )

        certificate_pdf.setFillColorRGB(0.20, 0.25, 0.30)
        certificate_pdf.setFont("Helvetica", 16)
        certificate_pdf.drawCentredString(
            421, 385,
            "This certificate is proudly presented to"
        )

        # Student name
        certificate_pdf.setFillColorRGB(0.04, 0.25, 0.38)
        certificate_pdf.setFont("Helvetica-Bold", 28)
        certificate_pdf.drawCentredString(
            421, 337,
            str(result["name"])[:55]
        )

        # Completion statement
        certificate_pdf.setFillColorRGB(0.20, 0.25, 0.30)
        certificate_pdf.setFont("Helvetica", 14)
        certificate_pdf.drawCentredString(
            421, 290,
            "for successfully completing the CareerCompass AI activities,"
        )
        certificate_pdf.drawCentredString(
            421, 265,
            "including learning activities, aptitude and speaking practice."
        )

        # Completion details
        certificate_pdf.setFillColorRGB(0.05, 0.45, 0.55)
        certificate_pdf.setFont("Helvetica-Bold", 14)
        certificate_pdf.drawCentredString(
            421, 205,
            f"Completion Progress: {progress}%"
        )

        certificate_pdf.setFillColorRGB(0.20, 0.25, 0.30)
        certificate_pdf.setFont("Helvetica", 12)
        certificate_pdf.drawCentredString(
            421, 170,
            f"Date of Completion: {date.today().strftime('%d-%m-%Y')}"
        )

        # Footer
        certificate_pdf.setStrokeColorRGB(0.78, 0.58, 0.18)
        certificate_pdf.setLineWidth(1)
        certificate_pdf.line(300, 125, 542, 125)

        certificate_pdf.setFillColorRGB(0.04, 0.25, 0.38)
        certificate_pdf.setFont("Helvetica-Bold", 13)
        certificate_pdf.drawCentredString(
            421, 98,
            "CareerCompass AI"
        )

        certificate_pdf.setFillColorRGB(0.35, 0.40, 0.45)
        certificate_pdf.setFont("Helvetica-Oblique", 9)
        certificate_pdf.drawCentredString(
            421, 75,
            "Explore your strengths. Build your future."
        )

        certificate_pdf.save()
        certificate_buffer.seek(0)

        st.success(
            "🎉 Congratulations! Your certificate is unlocked!"
        )

        st.download_button(
            "📥 Download Completion Certificate",
            data=certificate_buffer.getvalue(),
            file_name="CareerCompass_AI_Certificate.pdf",
            mime="application/pdf"
        )

    else:

        pending_items = []

        if not learning_completed:
            pending_items.append(
                f"Learning activities ({len(completed)}/5)"
            )

        if not aptitude_completed:
            pending_items.append("Aptitude assessment")

        if not speaking_completed:
            pending_items.append("Speaking practice")

        st.warning(
            "Your certificate is locked. Complete: "
            + ", ".join(pending_items)
            + "."
        )


    # --------------------------------------------------
    # CAREER COMPARISON
    # --------------------------------------------------

    st.subheader("⚖️ Compare Careers")

    # Include all CSV careers AND the careers recommended to this student.
    # This ensures newly added/recommended careers are selectable immediately.
    csv_careers = (
        career_data["Career"].dropna().astype(str).str.strip().tolist()
    )
    recommended_careers = [
        str(item[0]).strip()
        for item in result.get("recommendations", [])
        if item and str(item[0]).strip()
    ]
    # Remove duplicates without losing the original career names.
    unique_careers = {}
    for career_name in csv_careers + recommended_careers:
        cleaned_name = str(career_name).strip()
        if cleaned_name:
            unique_careers.setdefault(cleaned_name.casefold(), cleaned_name)

    comparison_options = sorted(
        unique_careers.values(),
        key=str.casefold
    )

    selected_comparison = st.multiselect(
        "Select careers to compare:",
        options=comparison_options,
        max_selections=3,
        key="career_comparison_select",
        placeholder="Search and select up to 3 careers"
    )

    if selected_comparison:
        selected_normalized = {name.casefold().strip() for name in selected_comparison}
        comparison = career_data[
            career_data["Career"].astype(str).str.casefold().str.strip().isin(selected_normalized)
        ]

        if not comparison.empty:
            st.dataframe(
                comparison[required],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.warning("Career details were not found in careers.csv. Please check the career database.")


    # --------------------------------------------------
    # CAREER REPORT PDF
    # --------------------------------------------------

    st.subheader("📄 Career Report")

    if st.button("📥 Generate Career Report"):

        buffer = BytesIO()

        pdf = canvas.Canvas(
            buffer,
            pagesize=(595, 842)
        )

        pdf.setTitle(
            "CareerCompass AI Detailed Career Report"
        )

        y_position = [790]

        def report_line(
            value="",
            size=10,
            bold=False,
            gap=6
        ):

            text_value = str(value)

            text_value = (
                text_value.encode(
                    "latin-1", "replace"
                ).decode("latin-1")
            )

            words = text_value.split()

            wrapped_lines = []
            current_line = ""

            for word in words:

                candidate = (
                    word if not current_line
                    else current_line + " " + word
                )

                if len(candidate) > 88 and current_line:
                    wrapped_lines.append(current_line)
                    current_line = word
                else:
                    current_line = candidate

            if current_line or not wrapped_lines:
                wrapped_lines.append(current_line)

            for part in wrapped_lines:

                if y_position[0] < 55:
                    pdf.showPage()
                    y_position[0] = 790

                pdf.setFont(
                    "Helvetica-Bold" if bold else "Helvetica",
                    size
                )

                pdf.drawString(
                    48,
                    y_position[0],
                    part
                )

                y_position[0] -= size + gap

        def report_heading(heading):

            y_position[0] -= 8

            report_line(
                heading,
                size=13,
                bold=True,
                gap=8
            )

        report_line(
            "CAREERCOMPASS AI - STUDENT CAREER REPORT",
            size=17,
            bold=True,
            gap=12
        )

        report_line(
            "Personalised career guidance and assessment summary",
            size=10,
            gap=14
        )

        report_heading("1. STUDENT PROFILE")

        report_line(f"Name: {result['name']}")
        report_line(f"Educational qualification: {result['education']}")
        report_line(f"Area of interest: {result['interest']}")
        report_line(f"Strongest skill: {result['skill']}")
        report_line(f"Preferred work type: {result['work']}")

        report_heading("2. CAREER ASSESSMENT RESPONSES")

        assessment_questions = [
            ("Q1. Activity enjoyed most", result.get("q1", "Not available")),
            ("Q2. Subject of interest", result.get("q2", "Not available")),
            ("Q3. Preferred task", result.get("q3", "Not available")),
            ("Q4. Strongest ability", result.get("q4", "Not available")),
            ("Q5. Preferred type of work", result.get("q5", "Not available")),
            ("Q6. Preferred work environment", result.get("q6", "Not available")),
        ]

        for question, answer in assessment_questions:
            report_line(f"{question}: {answer}")

        report_heading("3. RECOMMENDED CAREER OPTIONS")

        if recommendations:

            for career, match in recommendations:

                report_line(
                    f"{career} - {match}% match",
                    bold=True
                )

                career_rows = career_data[
                    career_data["Career"] == career
                ]

                if not career_rows.empty:

                    career_row = career_rows.iloc[0]

                    report_line(
                        f"Qualification: {career_row['Qualification']}"
                    )

                    report_line(
                        f"Skills required: {career_row['Skills']}"
                    )

                    report_line(
                        f"Learning areas: {career_row['Learning']}"
                    )

                    report_line(
                        f"Job opportunities: {career_row['Job Opportunities']}"
                    )

        else:

            report_line(
                "No matching career was found in the current career database."
            )

        report_heading("4. SKILL GAP ANALYSIS")

        if careers:

            primary_career = careers[0]

            primary_rows = career_data[
                career_data["Career"] == primary_career
            ]

            if not primary_rows.empty:

                primary_row = primary_rows.iloc[0]

                report_line(
                    f"Selected career: {primary_career}"
                )

                required_skills_report = [
                    item.strip()
                    for item in str(
                        primary_row["Skills"]
                    ).split(";")
                    if item.strip()
                ]

                for required_skill in required_skills_report:

                    if required_skill.lower() in result["skill"].lower():

                        report_line(
                            f"Matched skill: {required_skill}"
                        )

                    else:

                        report_line(
                            f"Skill to improve: {required_skill}"
                        )

        else:

            report_line(
                "Skill gap details are unavailable because no career was recommended."
            )

        report_heading("5. SUGGESTED LEARNING ROADMAP")

        report_line(
            "Step 1: Learn the fundamentals of the selected career."
        )

        report_line(
            "Step 2: Practise the tools and skills listed in the career details."
        )

        report_line(
            "Step 3: Complete beginner-level courses and practical exercises."
        )

        report_line(
            "Step 4: Build a small project to demonstrate your knowledge."
        )

        report_line(
            "Step 5: Prepare a resume and apply for suitable entry-level opportunities."
        )

        report_heading("6. APTITUDE ASSESSMENT")

        aptitude_score_report = st.session_state.get(
            "aptitude_score", 0
        )

        report_line(
            f"Status: {'Completed' if aptitude_completed else 'Pending'}"
        )

        report_line(
            f"Score: {aptitude_score_report}/5"
        )

        report_heading("7. PUBLIC SPEAKING PRACTICE")

        report_line(
            f"Status: {'Completed' if speaking_completed else 'Pending'}"
        )

        for i, prompt in enumerate(speaking_prompts):

            report_line(
                f"Prompt {i + 1}: {prompt}",
                bold=True
            )

            answer_text = st.session_state.get(
                f"speaking_q_{i}", ""
            ).strip()

            report_line(
                f"Response: {answer_text if answer_text else 'Not answered'}"
            )

        report_heading("8. LEARNING PROGRESS")

        report_line(
            f"Overall progress: {progress}%"
        )

        report_line(
            f"Learning activities completed: {len(completed)}/5"
        )

        for activity in learning_activities:

            status = (
                "Completed"
                if activity in completed
                else "Not completed"
            )

            report_line(
                f"{activity}: {status}"
            )

        report_line(
            f"Aptitude assessment: {'Completed' if aptitude_completed else 'Pending'}"
        )

        report_line(
            f"Speaking practice: {'Completed' if speaking_completed else 'Pending'}"
        )

        report_line(
            "",
            gap=4
        )

        report_line(
            "Generated by CareerCompass AI",
            size=9,
            bold=True
        )

        report_line(
            "This report is intended for educational career guidance.",
            size=8
        )

        pdf.save()
        buffer.seek(0)

        st.download_button(
            "⬇️ Download Detailed Career Report PDF",
            data=buffer.getvalue(),
            file_name="CareerCompass_AI_Detailed_Report.pdf",
            mime="application/pdf"
        )

else:

    st.info(
        "Complete your profile and click Get Career Guidance."
    )


# --------------------------------------------------
# CAREER FAQs
# --------------------------------------------------

st.divider()
st.subheader("💡 Career FAQs")

with st.expander("How does CareerCompass AI recommend careers?"):

    st.write(
        "It compares your selected interest, skills and assessment "
        "answers with career information stored in the CSV database."
    )

with st.expander("Do all careers require coding?"):

    st.write(
        "No. Many careers in media, business, teaching, "
        "healthcare and design do not require coding."
    )

with st.expander("How can I improve my career skills?"):

    st.write(
        "Practice regularly, complete courses and gain practical experience."
    )

with st.expander("Can students explore careers outside IT?"):

    st.write(
        "Yes. Students can explore many fields outside IT."
    )

with st.expander("What should I learn as a fresher?"):

    st.write(
        "Start with communication, computer fundamentals "
        "and skills related to your chosen career."
    )


# --------------------------------------------------
# ADMIN DASHBOARD
# --------------------------------------------------

with st.expander("Admin - View Saved Results"):

    admin_password = st.text_input(
        "Enter Admin Password",
        type="password"
    )

    try:

        configured_password = st.secrets.get(
            "admin_password",
            None
        )

    except Exception:

        configured_password = None

    if not configured_password:

        st.info(
            "Configure admin_password in Streamlit secrets "
            "to enable admin access."
        )

    elif admin_password == configured_password:

        try:

            connection = sqlite3.connect(
                "career_guidance.db"
            )

            data = pd.read_sql_query(
                "SELECT * FROM users",
                connection
            )

            connection.close()

            st.dataframe(
                data,
                use_container_width=True
            )

        except Exception as error:

            st.error(
                f"Could not load saved results: {error}"
            )

    elif admin_password:

        st.error("Incorrect password")
 