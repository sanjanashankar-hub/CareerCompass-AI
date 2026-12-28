import streamlit as st


def show_roadmap(selected_career):
    """Display a practical step-by-step roadmap for the selected career."""

    roadmaps = {
        "Legal Assistant": [
            "Understand the basics of the Indian legal system and the Constitution.",
            "Learn common legal terms and how to read simple legal documents.",
            "Practise typing, MS Word, email writing and document formatting.",
            "Learn how to organise case files, dates, notices and client records.",
            "Study basic court procedures and practise legal research using reliable sources.",
            "Build a sample legal-document portfolio and apply for trainee or entry-level roles in law offices.",
        ],
        "Paralegal": [
            "Learn the basics of the Indian legal system, civil law and criminal law.",
            "Study legal research, case reading and how to identify relevant information.",
            "Practise preparing case summaries, timelines and document checklists.",
            "Learn basic legal drafting, citation and file-management skills.",
            "Complete a relevant paralegal or legal-studies course where available.",
            "Apply for supervised trainee or paralegal roles; requirements vary by employer.",
        ],
        "Lawyer": [
            "Complete the required 10+2 qualification and choose a recognised law-degree route.",
            "Complete a recognised 5-year integrated LL.B. after 10+2, or a 3-year LL.B. after graduation.",
            "Study core subjects such as Constitutional Law, Contract Law, Criminal Law and Civil Procedure.",
            "Build research, drafting, communication and courtroom-presentation skills.",
            "Complete internships or supervised practical training during the law course.",
            "After the LL.B., meet the applicable State Bar Council enrolment and All India Bar Examination requirements to practise as an advocate.",
        ],
        "Police Sub-Inspector": [
            "Complete a recognised bachelor's degree and check the age and other eligibility rules in the latest official recruitment notification.",
            "Choose the state police or central police recruitment you want to apply for and download its official syllabus.",
            "Prepare general knowledge, current affairs, reasoning, language and other subjects listed in that notification.",
            "Practise previous-year papers and timed mock tests, then review mistakes regularly.",
            "Build fitness gradually and prepare for the physical standards and tests specified by the recruiting authority.",
            "If shortlisted, complete the prescribed physical tests, document verification, medical checks and training.",
        ],
        "Revenue Officer": [
            "Complete the degree or other qualification required by the relevant state recruitment notification.",
            "Understand the work of the revenue department, including land records, certificates and public-service administration.",
            "Learn basic revenue terminology and the relevant state land and revenue rules from reliable study material.",
            "Download the official examination syllabus and prepare general knowledge, current affairs, reasoning, language and role-specific topics.",
            "Practise previous-year papers and mock tests; improve computer, record-keeping and communication skills.",
            "Follow the official state recruitment website, apply when eligible and complete the notified selection stages.",
        ],
        "Government Administrative Assistant": [
            "Check the latest official notification because education, age and typing requirements differ between departments and posts.",
            "Strengthen computer fundamentals and practise MS Word, Excel, email and accurate data entry.",
            "Learn office procedures such as drafting letters, maintaining registers, filing documents and handling records responsibly.",
            "Prepare general knowledge, current affairs, reasoning, basic mathematics and language topics listed in the exam syllabus.",
            "Practise typing and computer-proficiency tests where required, using timed exercises.",
            "Apply through the official recruitment portal, keep documents ready and complete the notified selection stages.",
        ],
        "Civil Services Officer": [
            "Complete a recognised bachelor's degree; graduates from any stream can apply if they meet the current UPSC eligibility rules.",
            "Read the latest UPSC Civil Services Examination notification and syllabus on the official UPSC website before planning preparation.",
            "Build strong basics in Indian history, geography, Constitution and polity, economy, environment, science and current affairs.",
            "Read a reliable newspaper regularly, make short revision notes and connect current events with syllabus topics.",
            "Practise CSAT questions, objective questions and previous-year Preliminary papers under timed conditions.",
            "For the Main examination, practise structured answers, essay writing and the chosen optional subject; revise consistently.",
            "Prepare for the personality test by improving awareness, clear communication and balanced decision-making.",
            "After selection, complete the prescribed training and begin the service/cadre assigned under the official process.",
        ],
        "Public Sector Bank Officer": [
            "Complete a recognised bachelor's degree and check the latest eligibility rules for the specific bank officer examination.",
            "Prepare quantitative aptitude, reasoning ability and English language fundamentals.",
            "Study banking and financial awareness, basic economics, digital banking and current financial news.",
            "Practise previous-year questions and full-length timed mock tests; analyse accuracy and time management.",
            "Prepare for the selection stages listed in the notification, which may include a preliminary exam, main exam and interview.",
            "After selection, complete the bank's induction and role-specific training.",
        ],
        "Cybersecurity Analyst": [
            "Learn computer fundamentals and operating systems.",
            "Study networking and basic security concepts.",
            "Learn common security risks and safe defensive practices.",
            "Practise in authorised learning labs and beginner projects.",
            "Build a portfolio and prepare for entry-level cybersecurity roles.",
        ],
        "Cyber Forensics Analyst": [
            "Learn computer fundamentals and operating systems.",
            "Study digital-forensics concepts, evidence handling and documentation.",
            "Learn the legal and ethical principles for handling digital evidence.",
            "Practise with permitted training datasets and educational forensic tools.",
            "Complete relevant education or training and apply for supervised entry-level roles.",
        ],
        "Security Specialist": [
            "Learn information-security fundamentals.",
            "Study network security and risk management.",
            "Understand security policies, access control and incident reporting.",
            "Practise with authorised security labs and documentation exercises.",
            "Build relevant qualifications and apply for security roles.",
        ],
        "IT Support Specialist": [
            "Learn computer hardware and operating-system basics.",
            "Study computer networks and common troubleshooting methods.",
            "Practise solving common software and connectivity issues.",
            "Improve customer communication and ticket documentation.",
            "Build practical experience and apply for IT support roles.",
        ],
        "Web Developer": [
            "Learn HTML and CSS fundamentals.",
            "Study JavaScript and responsive web design.",
            "Practise building small websites.",
            "Learn version control and basic deployment.",
            "Create a portfolio and apply for junior web-development roles.",
        ],
        "Software Tester": [
            "Learn software testing fundamentals.",
            "Study manual testing and test-case writing.",
            "Practise reporting bugs clearly.",
            "Learn basic test-management and automation concepts.",
            "Create sample test cases and apply for trainee testing roles.",
        ],
        "Business Analyst": [
            "Learn business-analysis fundamentals.",
            "Improve Excel and presentation skills.",
            "Learn basic SQL and data interpretation.",
            "Practise writing requirements and process notes.",
            "Create sample analysis work and apply for junior roles.",
        ],
        "Marketing Executive": [
            "Learn marketing fundamentals.",
            "Study digital and social-media marketing.",
            "Practise creating simple campaign content.",
            "Learn basic analytics and campaign reporting.",
            "Build sample work and apply for entry-level marketing roles.",
        ],
        "HR Executive": [
            "Learn human-resource fundamentals.",
            "Study recruitment and interview coordination.",
            "Practise professional communication and record keeping.",
            "Learn basic payroll and HR software concepts.",
            "Apply for HR assistant or recruitment coordinator roles.",
        ],
        "Teacher": [
            "Choose the subject and age group you want to teach.",
            "Build strong subject knowledge.",
            "Learn teaching methods and lesson planning.",
            "Check the required degree and teaching qualification for the role.",
            "Gain supervised teaching practice and apply to eligible institutions.",
        ],
        "Tutor": [
            "Choose a subject you know well.",
            "Prepare simple lesson notes and examples.",
            "Practise explaining topics clearly.",
            "Try supervised or small-group teaching practice.",
            "Build a profile and apply for suitable tutoring opportunities.",
        ],
        "Lecturer": [
            "Complete a relevant postgraduate degree.",
            "Check current UGC and institution-specific eligibility requirements.",
            "Build subject expertise and presentation skills.",
            "Prepare for required eligibility tests where applicable.",
            "Apply to colleges or universities that match your qualifications.",
        ],
        "UI/UX Designer": [
            "Learn design principles and user-centred thinking.",
            "Study user research and wireframing.",
            "Practise with a design tool such as Figma.",
            "Create case studies and a design portfolio.",
            "Apply for junior UI/UX roles or internships.",
        ],
        "Graphic Designer": [
            "Learn colour, typography and layout fundamentals.",
            "Practise with graphic-design tools.",
            "Create posters, social posts and simple brand designs.",
            "Build a portfolio showing different design samples.",
            "Apply for junior design roles or freelance projects.",
        ],
        "Web Designer": [
            "Learn web-design principles and basic HTML/CSS.",
            "Study layout, colour, typography and accessibility.",
            "Practise responsive page design.",
            "Build a portfolio website.",
            "Apply for junior web-design roles.",
        ],
        "Healthcare Administrator": [
            "Learn healthcare administration fundamentals.",
            "Study hospital operations and patient-service workflows.",
            "Improve communication and office-management skills.",
            "Learn basic healthcare records and privacy practices.",
            "Check employer qualification requirements and apply for suitable roles.",
        ],
        "Medical Coder": [
            "Learn basic medical terminology.",
            "Study medical-coding concepts and relevant code sets.",
            "Complete recognised medical-coding training.",
            "Practise accuracy and documentation using training examples.",
            "Apply for entry-level roles that match your education and training.",
        ],
        "Health Information Technician": [
            "Learn health-information management basics.",
            "Study medical records and data quality.",
            "Understand privacy and confidentiality requirements.",
            "Learn relevant health-information systems.",
            "Check required qualifications and apply for suitable roles.",
        ],
        "Data Entry Specialist": [
            "Improve typing speed and accuracy.",
            "Learn MS Word and Excel basics.",
            "Practise data entry and checking.",
            "Learn file organisation and data privacy.",
            "Prepare a basic resume and apply for entry-level roles.",
        ],
        "Administrative Assistant": [
            "Learn office-administration basics.",
            "Practise MS Word, Excel and email.",
            "Improve communication and scheduling skills.",
            "Practise document filing and record keeping.",
            "Apply for entry-level administrative roles.",
        ],
        "Content Writer": [
            "Learn writing fundamentals.",
            "Practise grammar, vocabulary and clear structure.",
            "Study content writing and basic SEO.",
            "Create a writing portfolio.",
            "Apply for content-writing roles or suitable freelance work.",
        ],
        "Journalist": [
            "Build writing, research and interviewing skills.",
            "Learn news writing and media ethics.",
            "Practise verifying information and preparing reports.",
            "Create sample articles or reports.",
            "Check role requirements and apply for trainee opportunities.",
        ],
        "Photographer": [
            "Learn photography fundamentals.",
            "Understand camera settings, composition and lighting.",
            "Practise photo editing.",
            "Build a portfolio of original photographs.",
            "Apply to studios or develop suitable freelance work.",
        ],
    }

    # Normalise the selected career name so whitespace or letter-case differences
    # do not accidentally display the "not available" message.
    selected_name = str(selected_career or "").strip()
    roadmap_lookup = {name.casefold(): steps for name, steps in roadmaps.items()}
    roadmap = roadmap_lookup.get(selected_name.casefold())

    if roadmap:
        st.markdown("### Your step-by-step learning path")
        for index, step in enumerate(roadmap, start=1):
            st.write(f"**Step {index}:** {step}")
        if selected_name.casefold() == "lawyer":
            st.info(
                "Important: In India, becoming an advocate requires a recognised LL.B. "
                "and meeting the applicable Bar Council enrolment and examination rules. "
                "A 12th-pass student can explore the integrated 5-year law-degree route."
            )
        elif selected_name.casefold() == "legal assistant":
            st.info(
                "Entry requirements differ between employers. A 12th-pass applicant may "
                "find trainee or junior office-support opportunities, but legal training "
                "and practical skills can improve readiness."
            )
        elif selected_name.casefold() == "paralegal":
            st.info(
                "Paralegal job requirements vary. Check the employer's education and "
                "training requirements before applying."
            )
    else:
        st.info("A detailed roadmap for this career is not available yet.")
