
import streamlit as st


def show_resources(selected_career):

    resources = {
        "Cybersecurity Analyst": [
            "🌐 Computer Networking — Learn networking fundamentals",
            "🔐 Cybersecurity Fundamentals — Learn basic security concepts",
            "🛡️ Ethical Hacking — Learn ethical hacking fundamentals",
            "🐧 Linux Basics — Learn Linux commands and administration"
        ],

        "Security Specialist": [
            "🔐 Information Security — Learn security principles",
            "🌐 Network Security — Learn how to secure networks",
            "🛡️ Security Tools — Learn common security tools"
        ],

        "Cyber Forensics Analyst": [
            "🔎 Digital Forensics — Learn digital investigation",
            "💻 Computer Forensics — Learn evidence collection",
            "🕵️ Cybercrime Investigation — Learn investigation techniques"
        ],

        "IT Support Specialist": [
            "💻 Computer Hardware — Learn computer components",
            "🌐 Networking Basics — Learn network fundamentals",
            "🪟 Windows Administration — Learn operating system support",
            "🔧 Troubleshooting — Learn how to solve technical problems"
        ],

        "Software Tester": [
            "🧪 Software Testing — Learn testing fundamentals",
            "🐞 Bug Tracking — Learn how to identify and report bugs",
            "📋 Manual Testing — Practise manual testing",
            "🤖 Automation Testing — Understand automation basics"
        ],

        "Web Developer": [
            "🌐 HTML — Learn webpage structure",
            "🎨 CSS — Learn webpage styling",
            "⚙️ JavaScript — Learn interactive websites",
            "💻 Web Development Projects — Build simple websites"
        ],

        "Business Analyst": [
            "📊 Business Analysis — Learn business fundamentals",
            "📈 Excel — Learn data analysis using Excel",
            "📝 Requirement Analysis — Learn requirement gathering",
            "📉 Data Visualization — Learn charts and reporting"
        ],

        "Marketing Executive": [
            "📱 Digital Marketing — Learn online marketing",
            "🔍 SEO — Learn search engine optimization",
            "📢 Social Media Marketing — Learn social media promotion",
            "📊 Marketing Analytics — Learn campaign analysis"
        ],

        "HR Executive": [
            "👥 Human Resource Management — Learn HR fundamentals",
            "📄 Recruitment — Learn hiring processes",
            "💬 Communication Skills — Improve workplace communication",
            "📊 HR Analytics — Understand employee data"
        ],

        "Teacher": [
            "📚 Teaching Methods — Learn teaching techniques",
            "🗣️ Communication Skills — Improve explanation skills",
            "📝 Lesson Planning — Learn to prepare lessons",
            "💻 Digital Teaching — Explore online teaching tools"
        ],

        "Tutor": [
            "📖 Subject Knowledge — Strengthen subject fundamentals",
            "🗣️ Communication Skills — Learn effective explanation",
            "📝 Teaching Methods — Practise tutoring techniques",
            "💻 Online Tutoring — Explore online teaching platforms"
        ],

        "Lecturer": [
            "🎓 Subject Specialization — Develop advanced subject knowledge",
            "📚 Teaching Skills — Learn higher education teaching methods",
            "🔬 Research Skills — Understand academic research",
            "📝 Presentation Skills — Improve classroom presentations"
        ],

        "UI/UX Designer": [
            "🎨 UI Design — Learn user interface design",
            "🧠 UX Fundamentals — Understand user experience",
            "🖌️ Figma — Practise designing interfaces",
            "📱 Design Projects — Create sample app designs"
        ],

        "Graphic Designer": [
            "🎨 Graphic Design — Learn design fundamentals",
            "🖌️ Canva — Practise creating designs",
            "🖼️ Photoshop — Learn image editing",
            "📐 Typography — Understand fonts and layouts"
        ],

        "Web Designer": [
            "🌐 Web Design — Learn website design fundamentals",
            "🎨 HTML and CSS — Learn webpage structure and styling",
            "🖌️ Figma — Practise website layouts",
            "📱 Responsive Design — Learn mobile-friendly design"
        ],

        "Content Writer": [
            "✍️ Content Writing — Learn writing fundamentals",
            "📖 English Grammar — Improve grammar and vocabulary",
            "🔍 SEO Writing — Learn search engine optimization",
            "📰 Blog Writing — Practise writing articles and blogs",
            "📁 Writing Portfolio — Create writing samples"
        ],

        "Photographer": [
            "📸 Photography Basics — Learn photography fundamentals",
            "💡 Lighting and Composition — Understand photo composition",
            "📷 Camera Settings — Learn exposure and camera controls",
            "🖼️ Photo Editing — Practise photo editing",
            "📁 Photography Portfolio — Create a collection of photographs"
        ],

        "Healthcare Administrator": [
            "🏥 Healthcare Management — Learn hospital administration",
            "📋 Medical Records — Understand patient record management",
            "💻 Healthcare Software — Learn hospital information systems",
            "📊 Administration Skills — Learn office management"
        ],

        "Medical Coder": [
            "🩺 Medical Terminology — Learn medical terms",
            "📋 Medical Coding — Understand coding fundamentals",
            "📚 Anatomy — Learn basic human anatomy",
            "💻 Healthcare Records — Understand medical documentation"
        ],

        "Health Information Technician": [
            "🏥 Health Information Management — Learn health record management",
            "📋 Medical Records — Understand patient documentation",
            "💻 Healthcare Technology — Learn healthcare information systems",
            "🔐 Data Privacy — Learn patient data confidentiality"
        ],

        "Data Entry Specialist": [
            "⌨️ Typing Skills — Improve typing speed and accuracy",
            "📊 Microsoft Excel — Learn spreadsheets",
            "📝 Data Management — Learn accurate data handling",
            "💻 MS Office — Practise office applications"
        ],

        "Administrative Assistant": [
            "💻 MS Office — Learn Word, Excel and PowerPoint",
            "📅 Office Administration — Learn office procedures",
            "📧 Email Communication — Improve professional email writing",
            "📋 Time Management — Learn task organization"
        ]
    }

    st.subheader("📚 Recommended Learning Resources")

    selected_resources = resources.get(selected_career)

    if selected_resources:
        for resource in selected_resources:
            st.write("• " + resource)
    else:
        st.info("Learning resources for this career will be added soon.")
