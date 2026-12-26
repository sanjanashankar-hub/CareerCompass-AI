
import streamlit as st


def show_roadmap(selected_career):

    roadmaps = {
        "Content Writer": [
            "Learn Writing Fundamentals",
            "Practise Grammar and Vocabulary",
            "Learn Content Writing and SEO",
            "Create a Writing Portfolio",
            "Apply for Content Writer Jobs"
        ],

        "Cybersecurity Analyst": [
            "Learn Computer Networking",
            "Learn Cybersecurity Basics",
            "Learn Ethical Hacking",
            "Practise with Cybersecurity Tools",
            "Prepare for Cybersecurity Jobs"
        ],

        "IT Support Specialist": [
            "Learn Computer Hardware",
            "Learn Operating Systems",
            "Learn Computer Networking",
            "Practise Troubleshooting",
            "Prepare for IT Support Jobs"
        ],

        "Security Specialist": [
            "Learn Information Security Basics",
            "Learn Network Security",
            "Study Security Risks",
            "Practise Security Tools",
            "Prepare for Security Specialist Jobs"
        ],

        "Cyber Forensics Analyst": [
            "Learn Computer Fundamentals",
            "Study Digital Forensics",
            "Learn Evidence Collection",
            "Practise Forensic Tools",
            "Prepare for Cyber Forensics Jobs"
        ],

        "Web Developer": [
            "Learn HTML",
            "Learn CSS",
            "Learn JavaScript",
            "Build Practice Projects",
            "Prepare for Web Developer Jobs"
        ],

        "Software Tester": [
            "Learn Software Testing Basics",
            "Study Manual Testing",
            "Learn Test Case Writing",
            "Practise Bug Reporting",
            "Prepare for Software Testing Jobs"
        ],

        "Business Analyst": [
            "Learn Business Analysis Basics",
            "Learn Excel",
            "Learn SQL Basics",
            "Practise Data Analysis",
            "Prepare for Business Analyst Jobs"
        ],

        "Marketing Executive": [
            "Learn Marketing Fundamentals",
            "Study Digital Marketing",
            "Learn Social Media Marketing",
            "Practise Marketing Campaigns",
            "Prepare for Marketing Jobs"
        ],

        "HR Executive": [
            "Learn Human Resource Basics",
            "Study Recruitment",
            "Learn Communication Skills",
            "Understand Payroll and HR Tools",
            "Prepare for HR Executive Jobs"
        ],

        "Teacher": [
            "Build Strong Subject Knowledge",
            "Learn Teaching Methods",
            "Develop Communication Skills",
            "Practise Lesson Planning",
            "Meet Required Teaching Qualifications"
        ],

        "Tutor": [
            "Choose Your Subject",
            "Strengthen Subject Knowledge",
            "Develop Teaching Skills",
            "Practise Explaining Topics",
            "Find Tutoring Opportunities"
        ],

        "Lecturer": [
            "Master Your Subject",
            "Complete a Relevant Postgraduate Degree",
            "Develop Teaching Skills",
            "Check Required Eligibility Exams",
            "Apply for Lecturer Positions"
        ],

        "UI/UX Designer": [
            "Learn Design Principles",
            "Learn UI/UX Fundamentals",
            "Practise Figma",
            "Build a Design Portfolio",
            "Apply for UI/UX Designer Jobs"
        ],

        "Graphic Designer": [
            "Learn Graphic Design Basics",
            "Practise Colour and Typography",
            "Learn Design Tools",
            "Create a Design Portfolio",
            "Apply for Graphic Designer Jobs"
        ],

        "Web Designer": [
            "Learn HTML and CSS",
            "Study Web Design Principles",
            "Practise Responsive Design",
            "Build a Website Portfolio",
            "Apply for Web Designer Jobs"
        ],

        "Healthcare Administrator": [
            "Learn Healthcare Administration Basics",
            "Study Hospital Operations",
            "Develop Management Skills",
            "Learn Healthcare Records and Systems",
            "Apply for Healthcare Administration Jobs"
        ],

        "Medical Coder": [
            "Learn Medical Terminology",
            "Study Medical Coding Basics",
            "Learn ICD and CPT Coding",
            "Practise Medical Coding",
            "Apply for Medical Coder Jobs"
        ],

        "Health Information Technician": [
            "Learn Health Information Management",
            "Study Medical Records",
            "Learn Health Information Systems",
            "Practise Data Accuracy and Privacy",
            "Apply for Health Information Jobs"
        ],

        "Data Entry Specialist": [
            "Improve Typing Speed and Accuracy",
            "Learn MS Excel",
            "Practise Data Management",
            "Learn Data Quality Checking",
            "Apply for Data Entry Jobs"
        ],

        "Administrative Assistant": [
            "Learn Office Administration Basics",
            "Learn MS Word and Excel",
            "Improve Communication Skills",
            "Practise Scheduling and Documentation",
            "Apply for Administrative Assistant Jobs"
        ],

        "Photographer": [
            "Learn Photography Fundamentals",
            "Understand Camera Settings",
            "Practise Composition and Lighting",
            "Learn Photo Editing",
            "Build a Photography Portfolio"
        ]
    }

    roadmap = roadmaps.get(selected_career)

    if roadmap:
        for index, step in enumerate(roadmap, start=1):
            st.write(f"🔹 Step {index}: {step}")
    else:
        st.info("Roadmap for this career will be added soon.")
