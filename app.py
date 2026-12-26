
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
from io import BytesIO
from reportlab.pdfgen import canvas

from recommendation import calculate_match
from roadmap import show_roadmap
from resources import show_resources
from database import save_result, register_user, authenticate_user

st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🎓",
    layout="centered"
)

# LOGIN
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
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
                        new_name, new_username, new_password
                    )
                    if success:
                        st.success(message + " Please login.")
                    else:
                        st.error(message)

    st.stop()

st.sidebar.success(
    f"Welcome, {st.session_state.logged_in_name}!"
)

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

# LOAD CSV
DATA_FILE = Path(__file__).parent / "data" / "careers.csv"

if not DATA_FILE.exists():
    st.error("careers.csv was not found in the data folder.")
    st.stop()

career_data = pd.read_csv(DATA_FILE)
career_data.columns = career_data.columns.str.strip()

required = [
    "Career", "Qualification", "Skills",
    "Learning", "Job Opportunities"
]

if any(column not in career_data.columns for column in required):
    st.error("Please check the column names in careers.csv.")
    st.stop()

career_data = career_data.dropna(subset=["Career"])
career_data["Career"] = career_data["Career"].astype(str).str.strip()
career_data = career_data[career_data["Career"] != ""]

if "career_result" not in st.session_state:
    st.session_state.career_result = None

# HEADER
st.markdown("""
<div style="background:linear-gradient(135deg,#7C3AED,#4F46E5);
padding:25px;border-radius:15px;color:white;text-align:center;">
<h1 style="color:white;">Welcome to CareerCompass AI 🚀</h1>
<p>Discover your strengths, explore career paths, and build your future.</p>
</div>
""", unsafe_allow_html=True)

st.title("🎓 AI Career Guidance")
st.write("Find career options based on your interests and skills.")
st.divider()

# PROFILE
name = st.text_input("👤 Enter your name")

education = st.selectbox(
    "🎓 What is your current educational qualification?",
    [
        "Select qualification", "10th Pass", "12th Pass",
        "Diploma", "Currently pursuing Degree",
        "Graduate", "Postgraduate"
    ]
)

interest = st.selectbox(
    "💡 What are you interested in?",
    [
        "Select an interest", "Technology", "Cybersecurity",
        "Business", "Teaching", "Design", "Healthcare",
        "Finance", "Law", "Media", "Science",
        "Hospitality", "Government"
    ]
)

skill = st.selectbox(
    "⭐ What is your strongest skill?",
    [
        "Select a skill", "Communication", "Problem Solving",
        "Creativity", "Leadership", "Technical Skills"
    ]
)

work = st.selectbox(
    "💼 What type of work do you prefer?",
    ["Select work preference", "Work from home", "Office work", "Hybrid work"]
)

# ASSESSMENT
st.subheader("🧠 Career Assessment")

q1 = st.radio(
    "1. Which activity do you enjoy most?",
    [
        "Solving problems", "Helping people",
        "Creating designs and visuals",
        "Managing and organizing things",
        "Researching and discovering new things"
    ]
)

q2 = st.radio(
    "2. Which subject interests you most?",
    [
        "Computer Science", "Healthcare and Biology",
        "Business and Management", "Finance and Accounting",
        "Law and Society", "Arts and Design",
        "Teaching and Education", "Science and Research",
        "Media and Communication", "Hospitality and Tourism"
    ]
)

q3 = st.radio(
    "3. What type of task do you prefer?",
    [
        "Working with computers", "Working with people",
        "Creating new ideas", "Planning and managing",
        "Investigating and researching"
    ]
)

q4 = st.radio(
    "4. What is your strongest ability?",
    [
        "Communication", "Creativity", "Problem Solving",
        "Leadership", "Analytical Thinking", "Organization"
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
        "Office", "Work from home", "Hybrid",
        "Hospital or laboratory", "School or college",
        "Outdoor or field work"
    ]
)

# RECOMMENDATION ENGINE
interest_keywords = {
    "Technology": [
        "technology", "computer", "software", "web", "it support",
        "cyber", "security", "programming", "testing"
    ],
    "Cybersecurity": [
        "cyber", "security", "forensic", "network", "information security"
    ],
    "Business": [
        "business", "marketing", "management", "hr", "administrative"
    ],
    "Teaching": [
        "teacher", "tutor", "lecturer", "teaching", "education"
    ],
    "Design": [
        "design", "graphic", "photography", "creative", "visual"
    ],
    "Healthcare": [
        "health", "medical", "hospital", "nurse", "clinical"
    ],
    "Finance": [
        "finance", "account", "bank", "financial", "data entry"
    ],
    "Law": [
        "law", "legal", "forensic", "investigation"
    ],
    "Media": [
        "journalist", "content", "writer", "photographer",
        "marketing", "media", "communication"
    ],
    "Science": [
        "science", "research", "laboratory", "lab",
        "medical", "forensic", "analytical", "data"
    ],
    "Hospitality": [
        "hotel", "hospitality", "event", "tourism",
        "customer service"
    ],
    "Government": [
        "government", "civil", "officer", "administration"
    ]
}

def calculate_recommendations():
    results = []

    for _, row in career_data.iterrows():
        career = str(row["Career"])
        qualification = str(row["Qualification"])
        skills = str(row["Skills"])
        learning = str(row["Learning"])
        jobs = str(row["Job Opportunities"])

        career_text = (
            career + " " + qualification + " " +
            skills + " " + learning + " " + jobs
        ).lower()

        keywords = interest_keywords.get(interest, [])
        score = 0

        for keyword in keywords:
            if keyword in career_text:
                score += 12

        if skill.lower() in career_text:
            score += 15

        if q4.lower() in career_text:
            score += 8

        if q2 == "Science and Research" and any(
            word in career_text for word in
            ["research", "science", "laboratory", "lab", "forensic"]
        ):
            score += 15

        if q2 == "Media and Communication" and any(
            word in career_text for word in
            ["media", "communication", "writing", "content", "journalist"]
        ):
            score += 15

        if q2 == "Arts and Design" and any(
            word in career_text for word in
            ["design", "graphic", "photography", "visual"]
        ):
            score += 15

        if q2 == "Business and Management" and any(
            word in career_text for word in
            ["business", "management", "marketing", "hr"]
        ):
            score += 15

        if q2 == "Healthcare and Biology" and any(
            word in career_text for word in
            ["health", "medical", "hospital", "nurse"]
        ):
            score += 15

        if q2 == "Computer Science" and any(
            word in career_text for word in
            ["computer", "software", "web", "cyber", "it"]
        ):
            score += 15

        if q5 == "Designing and creating content" and any(
            word in career_text for word in
            ["design", "content", "writing", "photography", "media"]
        ):
            score += 10

        if q5 == "Researching and investigating" and any(
            word in career_text for word in
            ["research", "forensic", "investigation", "science"]
        ):
            score += 10

        if q5 == "Managing businesses and finances" and any(
            word in career_text for word in
            ["business", "finance", "marketing", "account", "management"]
        ):
            score += 10

        if q5 == "Teaching and guiding others" and any(
            word in career_text for word in
            ["teacher", "tutor", "lecturer", "education"]
        ):
            score += 10

        if q5 == "Solving technical challenges" and any(
            word in career_text for word in
            ["cyber", "security", "software", "computer", "technical"]
        ):
            score += 10

        if work == "Work from home" and "freelance" in jobs.lower():
            score += 5

        if work == "Office work" and any(
            word in jobs.lower() for word in ["offices", "companies", "banks"]
        ):
            score += 5

        if work == "Hybrid work" and any(
            word in jobs.lower() for word in ["companies", "it companies"]
        ):
            score += 5

        results.append((career, min(score, 100)))

    results.sort(key=lambda item: item[1], reverse=True)

    # Always show available careers if no strong keyword match exists.
    return results[:5]


# GENERATE GUIDANCE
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
        score = sum([2, 2, 2, 2, 2, 2])

        recommendations = calculate_recommendations()

        st.session_state.career_result = {
            "name": name.strip(),
            "education": education,
            "interest": interest,
            "skill": skill,
            "work": work,
            "score": score,
            "q1": q1,
            "q2": q2,
            "q3": q3,
            "q4": q4,
            "q5": q5,
            "q6": q6,
            "recommendations": recommendations
        }

        try:
            save_result(name.strip(), interest, skill, work, score)
        except Exception as error:
            st.warning(f"Database saving issue: {error}")

# DISPLAY RESULTS
result = st.session_state.career_result

if result:
    st.success(f"Hello {result['name']}! Here are your career options.")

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

    for career, match in recommendations:
        st.write(f"✅ **{career}** — {match}% Match")
        st.progress(match)

    st.subheader("📚 Career Details")

    for career in careers:
        row = career_data[career_data["Career"] == career].iloc[0]

        st.markdown(f"### 💼 {career}")
        st.write("🎓 **Qualification:**", row["Qualification"])
        st.write("🛠️ **Skills:**", row["Skills"])
        st.write("📖 **What to Learn:**", row["Learning"])
        st.write("🏢 **Job Opportunities:**", row["Job Opportunities"])
        st.divider()

    if careers:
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

        row = career_data[career_data["Career"] == selected_career].iloc[0]
        required_skills = [
            item.strip() for item in str(row["Skills"]).split(";")
        ]

        for item in required_skills:
            if item.lower() in result["skill"].lower():
                st.success(f"✅ {item}")
            else:
                st.warning(f"⚠️ {item} — needs improvement")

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
    st.info("Complete your profile and click Get Career Guidance.")

# FAQ
st.divider()
st.subheader("💡 Career FAQs")

with st.expander("How does CareerCompass AI recommend careers?"):
    st.write(
        "It compares your interests, skills and assessment answers "
        "with career information stored in the CSV database."
    )

with st.expander("Do all careers require coding?"):
    st.write("No. Many careers in media, business, teaching, healthcare and design do not require coding.")

with st.expander("How can I improve my career skills?"):
    st.write("Practice regularly, complete courses and gain practical experience.")

with st.expander("Can students explore careers outside IT?"):
    st.write("Yes. Students can explore many fields outside IT.")

with st.expander("What should I learn as a fresher?"):
    st.write("Start with communication, computer fundamentals and skills related to your chosen career.")

# ADMIN
with st.expander("Admin - View Saved Results"):
    admin_password = st.text_input("Enter Admin Password", type="password")

    try:
        configured_password = st.secrets.get("admin_password", None)
    except Exception:
        configured_password = None

    if not configured_password:
        st.info("Configure admin_password in Streamlit secrets to enable admin access.")

    elif admin_password == configured_password:
        try:
            connection = sqlite3.connect("career_guidance.db")
            data = pd.read_sql_query("SELECT * FROM users", connection)
            connection.close()
            st.dataframe(data, use_container_width=True)
        except Exception as error:
            st.error(f"Could not load saved results: {error}")

    elif admin_password:
        st.error("Incorrect password")
