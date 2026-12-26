
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
from io import BytesIO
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

    /* BACKGROUND */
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

    /* MAIN HEADINGS */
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

    /* NORMAL TEXT */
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

    /* LABELS */
    .stApp label,
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    .stApp [data-testid="stMarkdownContainer"] strong {
        color: #70cfff !important;
        font-size: 19px !important;
        font-weight: 600 !important;
    }

    /* INPUT BOXES */
    .stApp input,
    .stApp textarea {
        background-color: #102b46 !important;
        color: #c5e8ff !important;
        font-size: 19px !important;
        min-height: 45px !important;
    }

    /* DROPDOWNS */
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

    /* RADIO BUTTONS AND CHECKBOXES */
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

    /* BUTTONS */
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

    /* TABS */
    [data-baseweb="tab"] {
        color: #70cfff !important;
        font-size: 19px !important;
    }

    /* EXPANDERS */
    [data-testid="stExpander"] {
        background: rgba(17, 67, 88, 0.45) !important;
        border: 1px solid #267c91 !important;
        border-radius: 12px !important;
    }

    [data-testid="stExpander"] summary {
        color: #70cfff !important;
        font-size: 19px !important;
    }

    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background-color: #0a2238 !important;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: #b9e5f5 !important;
        font-size: 18px !important;
    }

    /* PROGRESS BAR */
    [data-testid="stProgressBar"] > div > div {
        background-color: #38d9c5 !important;
    }

    /* ALERTS */
    [data-testid="stAlert"] p {
        font-size: 18px !important;
    }

    /* FORM CONTAINER */
    [data-testid="stForm"] {
        background: rgba(17, 67, 88, 0.45) !important;
        padding: 25px !important;
        border-radius: 18px !important;
        border: 1px solid #267c91 !important;
    }

    /* DATA TABLE */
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
# DASHBOARD THEME
# --------------------------------------------------

apply_theme()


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
    "Technology": [
        "technology", "computer", "software", "web",
        "it support", "cyber", "security", "programming",
        "testing", "ui/ux", "network", "technical"
    ],
    "Cybersecurity": [
        "cyber", "security", "forensic", "network",
        "information security", "cybercrime"
    ],
    "Business": [
        "business", "marketing", "management",
        "human resources", " hr ", "administrative",
        "business analyst"
    ],
    "Teaching": [
        "teacher", "tutor", "lecturer", "teaching", "education"
    ],
    "Design": [
        "design", "graphic", "photography",
        "creative", "visual", "ui/ux"
    ],
    "Healthcare": [
        "health", "medical", "hospital", "nurse", "clinical"
    ],
    "Finance": [
        "finance", "account", "bank", "financial", "banking"
    ],
    "Law": [
        "law", "legal", "forensic", "investigation",
        "police", "criminal"
    ],
    "Media": [
        "journalist", "content", "writer", "photographer",
        "marketing", "media", "communication"
    ],
    "Science": [
        "science", "research", "laboratory", "lab",
        "medical research", "forensic", "analytical"
    ],
    "Hospitality": [
        "hotel", "hospitality", "event",
        "tourism", "customer service"
    ],
    "Government": [
        "government", "civil services", "civil",
        "public sector", "police", "revenue",
        "government administration"
    ]
}


# --------------------------------------------------
# RECOMMENDATION ENGINE
# --------------------------------------------------

def calculate_recommendations():

    results = []
    keywords = interest_keywords.get(interest, [])

    subject_keywords = {
        "Computer Science": ["computer", "software", "web", "cyber", "technology"],
        "Healthcare and Biology": ["health", "medical", "hospital", "clinical"],
        "Business and Management": ["business", "management", "marketing", "hr"],
        "Finance and Accounting": ["finance", "account", "bank", "financial"],
        "Law and Society": ["law", "legal", "police", "investigation"],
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
        "Researching and investigating": ["research", "forensic", "investigation", "science"]
    }

    for _, row in career_data.iterrows():

        career = str(row["Career"])
        skills = str(row["Skills"])
        learning = str(row["Learning"])
        jobs = str(row["Job Opportunities"])

        career_text = (career + " " + learning + " " + jobs).lower()
        skills_text = skills.lower()

        matched_keywords = [
            word for word in keywords if word in career_text
        ]

        if not matched_keywords:
            continue

        score = 35 + min(len(matched_keywords) * 12, 36)

        if skill.lower() in skills_text:
            score += 12

        if q4.lower() in skills_text:
            score += 8

        if any(word in career_text for word in subject_keywords.get(q2, [])):
            score += 10

        if any(word in career_text for word in task_keywords.get(q5, [])):
            score += 8

        if work == "Work from home" and "freelance" in jobs.lower():
            score += 3

        elif work == "Office work" and any(
            word in jobs.lower()
            for word in ["offices", "companies", "banks", "government"]
        ):
            score += 3

        elif work == "Hybrid work" and any(
            word in jobs.lower()
            for word in ["companies", "it companies"]
        ):
            score += 3

        results.append((career, min(score, 100)))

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

    # SKILL GRAPH
    st.subheader("📊 Skill Graph")

    skill_scores = {
        "Communication": 70,
        "Creativity": 65,
        "Problem Solving": 75,
        "Research": 60,
        "Analytical Thinking": 70
    }

    skill_scores[result["skill"]] = 85
    st.bar_chart(skill_scores)

    # PROGRESS TRACKER
    st.subheader("📈 Progress Tracker")

    completed = st.multiselect(
        "Select completed learning activities:",
        [
            "Communication Skills",
            "Computer Fundamentals",
            "Excel and Data Skills",
            "Career-specific Online Course",
            "Practical Project or Internship"
        ]
    )

    progress = len(completed) / 5

    st.progress(progress)
    st.write(f"Learning Progress: {int(progress * 100)}%")

    # CAREER COMPARISON
    st.subheader("⚖️ Compare Careers")

    selected_comparison = st.multiselect(
        "Select careers to compare:",
        careers,
        max_selections=3
    )

    if selected_comparison:

        comparison = career_data[
            career_data["Career"].isin(selected_comparison)
        ]

        st.dataframe(
            comparison[required],
            use_container_width=True,
            hide_index=True
        )

    # PDF REPORT
    st.subheader("📄 Career Report")

    if st.button("📥 Generate Career Report"):

        buffer = BytesIO()
        pdf = canvas.Canvas(buffer)

        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(50, 800, "CAREERCOMPASS AI REPORT")

        pdf.setFont("Helvetica", 11)

        lines = [
            f"Name: {result['name']}",
            f"Qualification: {result['education']}",
            f"Interest: {result['interest']}",
            f"Strongest Skill: {result['skill']}",
            f"Work Preference: {result['work']}",
            "",
            "RECOMMENDED CAREERS"
        ]

        y = 760

        for line in lines:
            pdf.drawString(50, y, line[:90])
            y -= 25

        for career, match in recommendations:

            if y < 60:
                pdf.showPage()
                pdf.setFont("Helvetica", 11)
                y = 800

            pdf.drawString(50, y, f"{career} - {match}% match")
            y -= 22

        pdf.save()
        buffer.seek(0)

        st.download_button(
            "⬇️ Download PDF Career Report",
            data=buffer.getvalue(),
            file_name="CareerCompass_AI_Report.pdf",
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
            "admin_password", None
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
            connection = sqlite3.connect("career_guidance.db")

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
            st.error(f"Could not load saved results: {error}")

    elif admin_password:
        st.error("Incorrect password")
