import streamlit as st
import pandas as pd
from reportlab.pdfgen import canvas
from pathlib import Path
from io import BytesIO

from recommendation import calculate_match
from assessment import calculate_score
from roadmap import show_roadmap
from resources import show_resources
from database import save_result, register_user, authenticate_user

# Page setup must be the first Streamlit command.
st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🎓",
    layout="centered"
)


# Student Login and Registration
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.image("logo.png.png", width=300)
        st.title("🎓 CareerCompass AI")
        st.subheader("Student Account")

        login_tab, register_tab = st.tabs(["Login", "Register"])

        with login_tab:
            with st.form("login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                login_button = st.form_submit_button("Login")

                if login_button:
                    student_name = authenticate_user(username, password)
                    if student_name:
                        st.session_state.logged_in = True
                        st.session_state.logged_in_name = student_name
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Invalid username or password.")

        with register_tab:
            with st.form("register_form"):
                new_name = st.text_input("Full Name")
                new_username = st.text_input("Create Username")
                new_password = st.text_input("Create Password", type="password")
                confirm_password = st.text_input("Confirm Password", type="password")
                register_button = st.form_submit_button("Register")

                if register_button:
                    if new_password != confirm_password:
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


st.sidebar.success(f"Welcome, {st.session_state.logged_in_name}!")

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.logged_in_name = ""
    st.rerun()

# Load career data safely.
DATA_FILE = Path(__file__).parent / "data" / "careers.csv"

if not DATA_FILE.exists():
    st.error(f"Career data file not found: {DATA_FILE}")
    st.stop()

career_data = pd.read_csv(DATA_FILE)

required_columns = [
    "Career", "Qualification", "Skills", "Learning", "Job Opportunities"
]
missing_columns = [col for col in required_columns if col not in career_data.columns]
if missing_columns:
    st.error("careers.csv is missing these columns: " + ", ".join(missing_columns))
    st.stop()

# Session state keeps results visible when Streamlit reruns the page.
if "career_result" not in st.session_state:
    st.session_state.career_result = None

st.markdown("""
<div style="background: linear-gradient(135deg, #7C3AED, #4F46E5);
padding: 30px; border-radius: 15px; color: white; text-align: center;">
<h1 style="color: white;">Welcome to CareerCompass AI 🚀</h1>
<p style="font-size: 18px;">Discover your strengths, explore career paths, and build your future.</p>
</div>
""", unsafe_allow_html=True)

st.title("🎓 AI Career Guidance")
st.write("Find career options based on your interests and skills.")
st.divider()

# Student profile
name = st.text_input("👤 Enter your name")

interest = st.selectbox(
    "💡 What are you interested in?",
    [
        "Select an interest", "Technology", "Cybersecurity", "Business",
        "Teaching", "Design", "Healthcare", "Finance", "Law", "Media",
        "Science", "Hospitality", "Government"
    ]
)

skill = st.selectbox(
    "⭐ What is your strongest skill?",
    ["Select a skill", "Communication", "Problem Solving",
     "Creativity", "Leadership", "Technical Skills"]
)

work = st.selectbox(
    "💼 What type of work do you prefer?",
    ["Select work preference", "Work from home", "Office work", "Hybrid work"]
)

# Six-question career assessment
st.subheader("🧠 Career Assessment")

q1 = st.radio(
    "1. Which activity do you enjoy most?",
    [
        "Solving problems",
        "Helping people",
        "Creating designs and visuals",
        "Managing and organizing things",
        "Researching and discovering new things"
    ],
    key="assessment_q1"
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
    ],
    key="assessment_q2"
)

q3 = st.radio(
    "3. What type of task do you prefer?",
    [
        "Working with computers",
        "Working with people",
        "Creating new ideas",
        "Planning and managing",
        "Investigating and researching"
    ],
    key="assessment_q3"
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
    ],
    key="assessment_q4"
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
    ],
    key="assessment_q5"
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
    ],
    key="assessment_q6"
)

def calculate_six_question_score(q1, q2, q3, q4, q5, q6):
    # A simple 0-12 assessment score. Each answer contributes up to 2 points.
    score = 0
    if q1 in ["Solving problems", "Helping people", "Creating designs and visuals",
              "Managing and organizing things", "Researching and discovering new things"]:
        score += 2
    if q2:
        score += 2
    if q3:
        score += 2
    if q4:
        score += 2
    if q5:
        score += 2
    if q6:
        score += 2
    return score

def calculate_extra_match(career, q4, q5, q6):
    # Small relevance adjustment using the three new answers.
    career_name = str(career).lower()
    bonus = 0
    if q4 == "Communication" and any(word in career_name for word in
            ["teacher", "tutor", "lawyer", "journalist", "writer", "hr", "marketing",
             "health", "nurse", "hotel", "event"]):
        bonus += 5
    elif q4 == "Creativity" and any(word in career_name for word in
            ["design", "writer", "journalist", "photographer", "web"]):
        bonus += 5
    elif q4 == "Problem Solving" and any(word in career_name for word in
            ["analyst", "cyber", "security", "software", "technician", "scientist"]):
        bonus += 5
    elif q4 == "Leadership" and any(word in career_name for word in
            ["manager", "officer", "business", "government", "hr"]):
        bonus += 5
    elif q4 == "Analytical Thinking" and any(word in career_name for word in
            ["analyst", "accountant", "finance", "research", "scientist", "coder"]):
        bonus += 5
    elif q4 == "Organization" and any(word in career_name for word in
            ["assistant", "administrator", "manager", "accountant", "event"]):
        bonus += 5

    if q5 == "Helping and caring for people" and any(word in career_name for word in
            ["health", "nurse", "doctor", "teacher", "tutor", "lawyer"]):
        bonus += 5
    elif q5 == "Designing and creating content" and any(word in career_name for word in
            ["design", "writer", "journalist", "photographer", "web"]):
        bonus += 5
    elif q5 == "Managing businesses and finances" and any(word in career_name for word in
            ["business", "marketing", "hr", "accountant", "financial", "bank", "manager"]):
        bonus += 5
    elif q5 == "Teaching and guiding others" and any(word in career_name for word in
            ["teacher", "tutor", "lecturer", "research assistant"]):
        bonus += 5
    elif q5 == "Researching and investigating" and any(word in career_name for word in
            ["research", "forensics", "lawyer", "scientist", "journalist"]):
        bonus += 5
    elif q5 == "Solving technical challenges" and any(word in career_name for word in
            ["cyber", "security", "web", "software", "it support", "technician"]):
        bonus += 5

    # Work environment is recorded in the profile; it does not change career suitability.
    return min(bonus, 10)

if st.button("🔍 Get Career Guidance", type="primary"):
    if (
        not name.strip()
        or interest == "Select an interest"
        or skill == "Select a skill"
        or work == "Select work preference"
    ):
        st.warning("Please complete your name, interest, strongest skill and work preference.")
    else:
        score = calculate_six_question_score(q1, q2, q3, q4, q5, q6)

        # Select careers from the student's chosen field.
        career_categories = {
            "Technology": [
                "Cybersecurity Analyst", "Security Specialist",
                "Cyber Forensics Analyst", "IT Support Specialist",
                "Web Developer", "Software Tester", "Test Analyst"
            ],
            "Cybersecurity": [
                "Cybersecurity Analyst", "Security Specialist",
                "Cyber Forensics Analyst"
            ],
            "Healthcare": [
                "Healthcare Administrator", "Medical Coder",
                "Health Information Technician", "Lab Technician",
                "Nurse", "Doctor"
            ],
            "Teaching": [
                "Teacher", "Tutor", "Lecturer", "Research Assistant"
            ],
            "Business": [
                "Business Analyst", "Marketing Executive", "HR Executive",
                "Administrative Assistant", "Business Manager"
            ],
            "Finance": [
                "Accountant", "Financial Analyst", "Bank Officer"
            ],
            "Law": [
                "Lawyer", "Legal Assistant"
            ],
            "Design": [
                "UI/UX Designer", "Graphic Designer", "Web Designer",
                "Fashion Designer", "Interior Designer"
            ],
            "Media": [
                "Journalist", "Content Writer", "Photographer"
            ],
            "Science": [
                "Research Assistant", "Lab Technician", "Scientist"
            ],
            "Hospitality": [
                "Hotel Manager", "Event Manager"
            ],
            "Government": [
                "Civil Services Officer", "Government Officer"
            ]
        }

        st.write("Selected interest:", repr(interest))
        careers = career_categories.get(interest.strip(), [])

        # Only show careers that are present in careers.csv.
        available_careers = set(career_data["Career"].astype(str).str.strip())
        careers = [career for career in careers if career in available_careers]

        if not careers:
            st.warning(
                "No careers for this field were found in careers.csv yet. "
                "Add matching career rows to the CSV and try again."
            )

        # Save the result so it remains visible after other button clicks.
        st.session_state.career_result = {
            "name": name.strip(),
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
            "careers": careers
        }

        # Save to the project's database module.
        try:
            save_result(name.strip(), interest, skill, work, score)
        except Exception as error:
            st.warning(f"Your guidance was generated, but saving to the database failed: {error}")

# Display saved result.
result = st.session_state.career_result

if result:
    name = result["name"]
    interest = result["interest"]
    skill = result["skill"]
    work = result["work"]
    score = result["score"]
    q1, q2, q3 = result["q1"], result["q2"], result["q3"]
    q4, q5, q6 = result["q4"], result["q5"], result["q6"]
    careers = result["careers"]

    st.success(f"Hello {name}! Here are your career options.")

    st.subheader("👤 Your Career Profile")
    st.write("**Name:**", name)
    st.write("**Interest:**", interest)
    st.write("**Strongest Skill:**", skill)
    st.write("**Work Preference:**", work)
    st.write("**Assessment Score:**", score)

    st.subheader("🎯 Recommended Career Options")
    for career in careers:
        try:
            match_percentage = calculate_match(
                career, interest, skill, q1, q2, q3
            )
            match_percentage += calculate_extra_match(career, q4, q5, q6)
            match_percentage = max(0, min(100, float(match_percentage)))
            st.write(f"✅ **{career}** — {match_percentage:.0f}% Match")
            st.progress(int(match_percentage))
        except Exception as error:
            st.warning(f"Could not calculate the match for {career}: {error}")

    # Career details
    career_details = {
        "Cybersecurity Analyst": {
            "Qualification": "BCA, B.Sc. Cybersecurity or related degree",
            "Skills": "Networking, Security Basics, Problem Solving",
            "Learning": "Cybersecurity, Networking, Ethical Hacking",
            "Job": "IT Companies, Security Firms, Banks"
        },
        "Security Specialist": {
            "Qualification": "Degree in Cybersecurity, IT or Computer Science",
            "Skills": "Network Security, Risk Analysis, Problem Solving",
            "Learning": "Information Security, Network Security",
            "Job": "IT Companies, Banks, Security Organizations"
        },
        "Cyber Forensics Analyst": {
            "Qualification": "Degree in Cybersecurity, Digital Forensics or related field",
            "Skills": "Investigation, Computer Skills, Attention to Detail",
            "Learning": "Digital Forensics, Cybercrime Investigation",
            "Job": "Cybersecurity Firms, Police Departments, Forensic Labs"
        },
        "IT Support Specialist": {
            "Qualification": "BCA, B.Sc. Computer Science or related degree",
            "Skills": "Troubleshooting, Communication, Computer Skills",
            "Learning": "Computer Networks, Hardware, Operating Systems",
            "Job": "IT Companies, Schools, Offices"
        },
        "Web Developer": {
            "Qualification": "BCA, B.Sc. Computer Science or related degree",
            "Skills": "HTML, CSS, JavaScript, Problem Solving",
            "Learning": "Web Development, Frontend and Backend",
            "Job": "IT Companies, Web Agencies, Freelance"
        },
        "Software Tester": {
            "Qualification": "BCA, B.Sc. Computer Science or related degree",
            "Skills": "Testing, Problem Solving, Attention to Detail",
            "Learning": "Software Testing, Manual Testing, Automation Basics",
            "Job": "Software Companies, IT Companies"
        },
        "Business Analyst": {
            "Qualification": "BCA, BBA, B.Com or related degree",
            "Skills": "Communication, Problem Solving, Analytical Skills",
            "Learning": "Business Analysis, Excel, SQL",
            "Job": "IT Companies, Consulting Firms, Businesses"
        },
        "Marketing Executive": {
            "Qualification": "BBA, B.Com, BA or related degree",
            "Skills": "Communication, Creativity, Marketing Skills",
            "Learning": "Digital Marketing, Social Media Marketing",
            "Job": "Marketing Agencies, Companies, Startups"
        },
        "HR Executive": {
            "Qualification": "BBA, B.Com, BA or related degree",
            "Skills": "Communication, Organization, People Skills",
            "Learning": "Human Resources, Recruitment, Payroll Basics",
            "Job": "Companies, HR Departments, Recruitment Firms"
        },
        "Teacher": {
            "Qualification": "Relevant degree with required teaching qualification",
            "Skills": "Communication, Patience, Presentation",
            "Learning": "Teaching Methods, Subject Knowledge",
            "Job": "Schools, Educational Institutions"
        },
        "Tutor": {
            "Qualification": "Degree or subject-specific qualification",
            "Skills": "Communication, Teaching, Patience",
            "Learning": "Teaching Methods, Online Teaching",
            "Job": "Coaching Centers, Online Platforms, Private Tutoring"
        },
        "Lecturer": {
            "Qualification": "Postgraduate degree in the relevant subject",
            "Skills": "Communication, Presentation, Subject Knowledge",
            "Learning": "Advanced Subject Knowledge, Teaching Methods",
            "Job": "Colleges, Universities, Educational Institutions"
        },
        "UI/UX Designer": {
            "Qualification": "Degree or diploma in Design, Computer Science or related field",
            "Skills": "Creativity, Design Thinking, Communication",
            "Learning": "UI/UX Design, Figma, User Research",
            "Job": "IT Companies, Design Agencies, Startups"
        },
        "Graphic Designer": {
            "Qualification": "Degree or diploma in Graphic Design or related field",
            "Skills": "Creativity, Visual Design, Communication",
            "Learning": "Graphic Design, Photoshop, Illustrator",
            "Job": "Design Agencies, Companies, Freelance"
        },
        "Web Designer": {
            "Qualification": "Degree or diploma in Web Design or related field",
            "Skills": "HTML, CSS, Creativity, Design",
            "Learning": "Web Design, UI Design, HTML and CSS",
            "Job": "IT Companies, Web Agencies, Freelance"
        },
        "Healthcare Administrator": {
            "Qualification": "BCA, BBA, Healthcare Management or related degree",
            "Skills": "Communication, Management, Computer Skills",
            "Learning": "Healthcare Management, Hospital Administration",
            "Job": "Hospitals, Clinics, Healthcare Companies"
        },
        "Medical Coder": {
            "Qualification": "Any degree with Medical Coding training",
            "Skills": "Medical Terminology, Computer Skills, Attention to Detail",
            "Learning": "Medical Coding, ICD and CPT basics",
            "Job": "Hospitals, Medical Coding Companies, RCM Companies"
        },
        "Health Information Technician": {
            "Qualification": "Degree or diploma in Health Information Management",
            "Skills": "Data Management, Computer Skills, Accuracy",
            "Learning": "Health Information Systems, Medical Records",
            "Job": "Hospitals, Clinics, Healthcare Organizations"
        },
        "Data Entry Specialist": {
            "Qualification": "12th pass or any degree",
            "Skills": "Typing, Computer Skills, Accuracy",
            "Learning": "MS Office, Excel, Data Management",
            "Job": "Companies, Offices, BPOs"
        },
        "Administrative Assistant": {
            "Qualification": "12th pass or any degree",
            "Skills": "Organization, Communication, Computer Skills",
            "Learning": "MS Office, Documentation, Office Administration",
            "Job": "Companies, Schools, Offices"
        }
    }

    st.subheader("📚 Career Details")
    for career in careers:
        career_row = career_data[
            career_data["Career"].astype(str).str.strip() == career
        ]
        if career in career_details:
            details = career_details[career]
            qualification = details["Qualification"]
            skills_text = details["Skills"]
            learning_text = details["Learning"]
            jobs_text = details["Job"]
        elif not career_row.empty:
            row = career_row.iloc[0]
            qualification = str(row["Qualification"])
            skills_text = str(row["Skills"])
            learning_text = str(row["Learning"])
            jobs_text = str(row["Job Opportunities"])
        else:
            continue

        st.markdown(f"### 💼 {career}")
        st.write("🎓 **Qualification:**", qualification)
        st.write("🛠️ **Skills:**", skills_text)
        st.write("📖 **What to Learn:**", learning_text)
        st.write("🏢 **Job Opportunities:**", jobs_text)
        st.write(
            f"💡 **Why this career matches you:** You selected {interest} "
            f"as your interest, {skill} as your strongest skill, "
            f"and prefer {work.lower()}."
        )
        st.divider()

    if careers:
        # Roadmap and resources for the first recommended career.
        selected_career = careers[0]
        st.subheader(f"🛣️ Career Roadmap — {selected_career}")
        try:
            show_roadmap(selected_career)
        except Exception as error:
            st.error(f"Roadmap could not be displayed: {error}")

        st.subheader(f"📚 Learning Resources — {selected_career}")
        try:
            show_resources(selected_career)
        except Exception as error:
            st.error(f"Learning resources could not be displayed: {error}")

        # Skill gap analysis from careers.csv.
        st.subheader("🔍 Skill Gap Analysis")
        career_row = career_data[
            career_data["Career"].astype(str).str.strip() == selected_career
        ]

        if not career_row.empty:
            skills_value = str(career_row.iloc[0]["Skills"])
            required_skills = [
                item.strip() for item in skills_value.split(";") if item.strip()
            ]
            st.write(f"### Skills required for {selected_career}")

            for required_skill in required_skills:
                if required_skill.lower() in skill.lower():
                    st.success(f"✅ {required_skill}")
                else:
                    st.warning(f"⚠️ {required_skill} — needs improvement")
        else:
            st.info("No skill-gap data was found for this career in careers.csv.")

    
    # Skill graph
    st.subheader("📊 Skill Graph")

    if interest == "Healthcare":
        skill_scores = {
            "Communication": 70,
            "Medical Knowledge": 60,
            "Attention to Detail": 75,
            "Management": 65,
            "Computer Skills": 55
        }

    elif interest == "Law":
        skill_scores = {
            "Communication": 80,
            "Legal Research": 65,
            "Critical Thinking": 75,
            "Writing": 70,
            "Problem Solving": 60
        }

    elif interest == "Business":
        skill_scores = {
            "Leadership": 75,
            "Communication": 80,
            "Management": 70,
            "Analytical Thinking": 65,
            "Problem Solving": 60
        }

    elif interest == "Teaching":
        skill_scores = {
            "Communication": 80,
            "Subject Knowledge": 75,
            "Presentation": 70,
            "Patience": 65,
            "Leadership": 60
        }

    elif interest == "Design":
        skill_scores = {
            "Creativity": 85,
            "Visual Design": 75,
            "Communication": 65,
            "Design Thinking": 70,
            "Problem Solving": 60
        }

    elif interest == "Finance":
        skill_scores = {
            "Accounting": 80,
            "Mathematics": 75,
            "Analytical Thinking": 70,
            "Accuracy": 85,
            "Problem Solving": 65
        }

    elif interest == "Media":
        skill_scores = {
            "Writing": 80,
            "Communication": 85,
            "Creativity": 75,
            "Research": 70,
            "Presentation": 65
        }

    elif interest == "Science":
        skill_scores = {
            "Research": 80,
            "Scientific Knowledge": 75,
            "Analytical Thinking": 70,
            "Accuracy": 75,
            "Problem Solving": 65
        }

    elif interest == "Hospitality":
        skill_scores = {
            "Customer Service": 85,
            "Communication": 80,
            "Management": 70,
            "Organization": 75,
            "Teamwork": 65
        }

    elif interest == "Government":
        skill_scores = {
            "General Knowledge": 80,
            "Communication": 70,
            "Reasoning": 75,
            "Leadership": 65,
            "Problem Solving": 70
        }

    else:
        skill_scores = {
            "Programming": 60,
            "Problem Solving": 80,
            "Communication": 50,
            "Logical Reasoning": 70,
            "Analytical Thinking": 65
        }

    st.bar_chart(skill_scores)

    # Progress tracker
    st.subheader("📈 Progress Tracker")
    completed_courses = st.multiselect(
        "Select completed learning activities:",
        [
            "Communication Skills",
            "Computer Fundamentals",
            "Excel and Data Skills",
            "Career-specific Online Course",
            "Practical Project or Internship"
        ],
        key="completed_learning_activities"
    )
    progress = len(completed_courses) / 5
    st.progress(progress)
    st.write(f"Learning Progress: {int(progress * 100)}%")

    # Compare recommended careers.
    st.subheader("⚖️ Compare Careers")
    comparison_careers = st.multiselect(
        "Select careers to compare:",
        careers,
        max_selections=3,
        key="careers_to_compare"
    )
    if comparison_careers:
        comparison_data = career_data[
            career_data["Career"].isin(comparison_careers)
        ]
        st.dataframe(
            comparison_data[
                ["Career", "Qualification", "Skills", "Learning", "Job Opportunities"]
            ],
            use_container_width=True,
            hide_index=True
        )

else:
    st.info("Complete your profile and assessment, then click **Get Career Guidance** to see your results.")

# PDF report
st.divider()
st.subheader("📄 Career Report")

if st.button("📥 Generate Career Report"):
    if not result:
        st.warning("Please complete the career assessment first.")
    else:
        pdf_buffer = BytesIO()
        pdf = canvas.Canvas(pdf_buffer)

        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(50, 800, "CAREERCOMPASS AI REPORT")

        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, 760, "PERSONAL INFORMATION")

        pdf.setFont("Helvetica", 11)
        pdf.drawString(50, 735, f"Name: {result['name'][:70]}")
        pdf.drawString(50, 715, f"Interest: {result['interest']}")
        pdf.drawString(50, 695, f"Strongest Skill: {result['skill']}")
        pdf.drawString(50, 675, f"Work Preference: {result['work']}")
        pdf.drawString(50, 655, f"Assessment Score: {result['score']}")
        pdf.drawString(50, 635, f"Ability: {result['q4'][:65]}")
        pdf.drawString(50, 615, f"Work Interest: {result['q5'][:65]}")

        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, 585, "RECOMMENDED CAREERS")

        y = 560
        pdf.setFont("Helvetica", 11)
        for career in result["careers"]:
            if y < 70:
                pdf.showPage()
                y = 800
                pdf.setFont("Helvetica", 11)

            try:
                match = calculate_match(
                    career, result["interest"], result["skill"],
                    result["q1"], result["q2"], result["q3"]
                )
                match += calculate_extra_match(
                    career, result["q4"], result["q5"], result["q6"]
                )
                match = max(0, min(100, float(match)))
                line = f"{career} - {match:.0f}% match"
            except Exception:
                line = career

            pdf.drawString(50, y, line[:95])
            y -= 22

        pdf.save()
        pdf_buffer.seek(0)

        st.download_button(
            label="⬇️ Download PDF Career Report",
            data=pdf_buffer.getvalue(),
            file_name="CareerCompass_AI_Report.pdf",
            mime="application/pdf"
        )

# FAQs
st.divider()
st.subheader("💡 Career FAQs")

with st.expander("How does CareerCompass AI recommend careers?"):
    st.write("It uses your selected interest, strongest skill, work preference and six assessment answers to suggest careers from the matching field.")

with st.expander("Do all careers require coding?"):
    st.write("No. Careers in healthcare, teaching, finance, law, media, hospitality and many business roles do not require programming.")

with st.expander("How can I improve my career skills?"):
    st.write("Practice regularly, complete online courses, build projects and gain internship or practical experience.")

with st.expander("Can students explore careers outside IT?"):
    st.write("Yes. Students can explore healthcare, teaching, finance, law, design, media, science, hospitality and government careers. Some roles require specific qualifications.")

with st.expander("What should I learn as a fresher?"):
    st.write("Start with communication, computer fundamentals, Excel, SQL, Python basics and skills related to your chosen career.")

# Admin section
with st.expander("Admin - View Saved Results"):
    admin_password = st.text_input("Enter Admin Password", type="password")

    try:
        configured_password = st.secrets.get("admin_password", None)
    except Exception:
        configured_password = None

    if not configured_password:
        st.info("Admin password is not configured. Add admin_password to your Streamlit secrets to enable this section.")
    elif admin_password and admin_password == configured_password:
        import sqlite3

        try:
            conn = sqlite3.connect("career_guidance.db")
            data = pd.read_sql_query("SELECT * FROM users", conn)
            conn.close()

            if "name" in data.columns:
                search_name = st.text_input("Search by name", key="admin_search_name")
                if search_name:
                    data = data[
                        data["name"].astype(str).str.contains(
                            search_name, case=False, na=False
                        )
                    ]

            st.dataframe(data, use_container_width=True)
        except Exception as error:
            st.error(f"Could not load saved results: {error}")
    elif admin_password:
        st.error("Incorrect password")

# Admin management tools are shown only after successful admin authentication.
if configured_password and admin_password == configured_password:
    st.header("⚙️ Admin Career Management")

    with st.expander("➕ Add New Career"):
        new_career = st.text_input("Career Name", key="admin_new_career")
        qualification = st.text_input("Qualification", key="admin_new_qualification")
        skills = st.text_input("Required Skills", key="admin_new_skills")
        learning = st.text_input("Learning Resources", key="admin_new_learning")
        jobs = st.text_input("Job Opportunities", key="admin_new_jobs")

        if st.button("Add Career"):
            if new_career.strip():
                careers_df = pd.read_csv(DATA_FILE)
                if new_career.strip() in careers_df["Career"].astype(str).tolist():
                    st.warning("That career already exists.")
                else:
                    new_row = pd.DataFrame([{
                        "Career": new_career.strip(),
                        "Qualification": qualification,
                        "Skills": skills,
                        "Learning": learning,
                        "Job Opportunities": jobs
                    }])
                    careers_df = pd.concat([careers_df, new_row], ignore_index=True)
                    careers_df.to_csv(DATA_FILE, index=False)
                    st.success("Career added successfully!")
                    st.rerun()
            else:
                st.warning("Enter a career name.")

    with st.expander("✏️ Edit or Delete Career"):
        careers_df = pd.read_csv(DATA_FILE)
        if careers_df.empty:
            st.info("No careers are available to edit or delete.")
        else:
            selected_admin_career = st.selectbox(
                "Select Career", careers_df["Career"].astype(str).tolist(),
                key="admin_selected_career"
            )
            row_index = careers_df[
                careers_df["Career"].astype(str) == selected_admin_career
            ].index[0]

            edit_qualification = st.text_input(
                "Edit Qualification", str(careers_df.loc[row_index, "Qualification"]),
                key="admin_edit_qualification"
            )
            edit_skills = st.text_input(
                "Edit Skills", str(careers_df.loc[row_index, "Skills"]),
                key="admin_edit_skills"
            )
            edit_learning = st.text_input(
                "Edit Learning Resources", str(careers_df.loc[row_index, "Learning"]),
                key="admin_edit_learning"
            )
            edit_jobs = st.text_input(
                "Edit Job Opportunities", str(careers_df.loc[row_index, "Job Opportunities"]),
                key="admin_edit_jobs"
            )

            if st.button("Update Career"):
                careers_df.loc[row_index, "Qualification"] = edit_qualification
                careers_df.loc[row_index, "Skills"] = edit_skills
                careers_df.loc[row_index, "Learning"] = edit_learning
                careers_df.loc[row_index, "Job Opportunities"] = edit_jobs
                careers_df.to_csv(DATA_FILE, index=False)
                st.success("Career updated successfully!")
                st.rerun()

            if st.button("Delete Career"):
                careers_df = careers_df.drop(row_index)
                careers_df.to_csv(DATA_FILE, index=False)
                st.success("Career deleted successfully!")
                st.rerun()

    with st.expander("👨‍🎓 Manage Students"):
        import sqlite3

        try:
            connection = sqlite3.connect("career_guidance.db")
            students = pd.read_sql_query(
                "SELECT id, name, interest, skill, work_preference, score FROM users",
                connection
            )
            connection.close()
            st.dataframe(students, use_container_width=True, hide_index=True)
        except Exception as error:
            st.error(f"Could not load student records: {error}")
