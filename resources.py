import streamlit as st


def show_resources(selected_career):
    """Show learning resources relevant to the selected career."""

    st.markdown("### Relevant online learning and reference resources")
    st.write(
        "Choose a resource to study the basics, practise skills and explore "
        "further learning. Check each provider for current fees and eligibility."
    )

    resources = {
        "Legal Assistant": [
            (
                "India Code – Central and State Laws",
                "https://www.indiacode.nic.in/",
                "Official Government of India portal for reading legislation and Acts."
            ),
            (
                "Supreme Court of India – Constitution",
                "https://www.sci.gov.in/constitution/",
                "Official introduction to the Constitution and the Indian legal framework."
            ),
            (
                "eCourts Services",
                "https://ecourts.gov.in/ecourts_home/",
                "Court-service information and public access to case-related services."
            ),
            (
                "Supreme Court of India – Judges Library",
                "https://www.sci.gov.in/judges-library/",
                "Legal literature, legislation, reports and research references."
            ),
            (
                "Nyaaya – Understand the Law",
                "https://nyaaya.org/",
                "Plain-language explainers about laws and legal rights in India."
            ),
            (
                "PRS Legislative Research",
                "https://prsindia.org/",
                "Understand bills, legislation, parliamentary work and policy issues."
            ),
        ],
        "Paralegal": [
            (
                "India Code – Central and State Laws",
                "https://www.indiacode.nic.in/",
                "Official source for reading Acts and legislation."
            ),
            (
                "Supreme Court of India – Judges Library",
                "https://www.sci.gov.in/judges-library/",
                "Legal research references, reports and legal literature."
            ),
            (
                "eCourts Services",
                "https://ecourts.gov.in/ecourts_home/",
                "Learn about court services and case-information facilities."
            ),
            (
                "Nyaaya – Understand the Law",
                "https://nyaaya.org/",
                "Beginner-friendly explanations of Indian laws and legal processes."
            ),
            (
                "PRS Legislative Research",
                "https://prsindia.org/",
                "Read summaries and research on bills and public policy."
            ),
        ],
        "Lawyer": [
            (
                "India Code – Central and State Laws",
                "https://www.indiacode.nic.in/",
                "Official legislation repository for legal study and research."
            ),
            (
                "Supreme Court of India – Judgments and Orders",
                "https://www.sci.gov.in/",
                "Official Supreme Court information, judgments and orders."
            ),
            (
                "Supreme Court of India – Constitution",
                "https://www.sci.gov.in/constitution/",
                "Study the constitutional structure and fundamental legal principles."
            ),
            (
                "eCourts Services",
                "https://ecourts.gov.in/ecourts_home/",
                "Explore court services and publicly available case information."
            ),
            (
                "Supreme Court of India – Judges Library",
                "https://www.sci.gov.in/judges-library/",
                "Legal literature, statutes, law reports and research references."
            ),
            (
                "PRS Legislative Research",
                "https://prsindia.org/",
                "Research bills, legislation and parliamentary policy discussions."
            ),
        ],
        "Government Administrative Assistant": [
            ("SSC – Staff Selection Commission", "https://ssc.gov.in/", "Official notifications and recruitment information for central government posts."),
            ("Karnataka Public Service Commission", "https://kpsc.kar.nic.in/", "Official Karnataka government recruitment notifications and examination information."),
            ("National Career Service", "https://www.ncs.gov.in/", "Government career information, job search and employment services."),
            ("SWAYAM", "https://swayam.gov.in/", "Online courses to improve communication, computer and office skills."),
        ],
        "Administrative Assistant": [
            ("Microsoft Support", "https://support.microsoft.com/", "Word, Excel, Outlook and office-productivity help."),
            ("GCFGlobal – Computer Basics", "https://edu.gcfglobal.org/en/subjects/computers/", "Beginner computer and office-skills lessons."),
        ],
        "Civil Services Officer": [
            ("UPSC – Union Public Service Commission", "https://upsc.gov.in/", "Official civil services notifications, syllabus, examination calendar and previous papers."),
            ("Karnataka Public Service Commission", "https://kpsc.kar.nic.in/", "Official state civil-service recruitment notifications and examination information."),
            ("NCERT", "https://ncert.nic.in/textbook.php", "School textbooks useful for building general-studies foundations."),
            ("Press Information Bureau", "https://pib.gov.in/", "Official government updates for current-affairs preparation."),
        ],
        "Public Sector Bank Officer": [
            ("Institute of Banking Personnel Selection", "https://www.ibps.in/", "Official public-sector bank recruitment notifications and examination information."),
            ("State Bank of India Careers", "https://sbi.co.in/web/careers", "Official SBI recruitment notices and application information."),
            ("Reserve Bank of India", "https://www.rbi.org.in/", "Official banking, finance and economic-awareness information."),
        ],
        "Revenue Officer": [
            ("Karnataka Public Service Commission", "https://kpsc.kar.nic.in/", "Official Karnataka recruitment notifications and examination details."),
            ("Karnataka Revenue Department", "https://revenue.karnataka.gov.in/", "Official information about revenue administration and land-record services."),
            ("India Code", "https://www.indiacode.nic.in/", "Official source for reading central and state legislation."),
        ],
        "Police Sub-Inspector": [
            ("Karnataka State Police", "https://ksp.karnataka.gov.in/", "Official police recruitment and department information."),
            ("Karnataka Public Service Commission", "https://kpsc.kar.nic.in/", "Official state recruitment notices and examination information."),
            ("National Career Service", "https://www.ncs.gov.in/", "Government career and employment information."),
        ],
        "Cybersecurity Analyst": [
            ("Microsoft Learn – Security", "https://learn.microsoft.com/training/browse/?products=security", "Security learning paths and technical modules."),
            ("IBM SkillsBuild", "https://skillsbuild.org/", "Free technology and professional-skills learning; credentials on eligible courses."),
            ("Cisco Networking Academy", "https://www.netacad.com/", "Networking and cybersecurity courses."),
            ("Fortinet Training Institute", "https://www.fortinet.com/training-certification", "Self-paced cybersecurity training."),
            ("Google Cybersecurity Certificate", "https://www.coursera.org/professional-certificates/google-cybersecurity", "Professional certificate; check subscription fees."),
        ],
        "Cyber Forensics Analyst": [
            ("Autopsy Digital Forensics", "https://www.autopsy.com/", "Digital-forensics software and learning information."),
            ("IBM SkillsBuild", "https://skillsbuild.org/", "Cybersecurity and digital-skills learning."),
            ("Cisco Networking Academy", "https://www.netacad.com/", "Networking and cybersecurity fundamentals."),
            ("Microsoft Learn", "https://learn.microsoft.com/training/", "Free technical learning paths."),
        ],
        "Security Specialist": [
            ("Microsoft Learn – Security", "https://learn.microsoft.com/training/browse/?products=security", "Security learning paths."),
            ("IBM SkillsBuild", "https://skillsbuild.org/", "Cybersecurity and digital-skills learning."),
            ("Cisco Networking Academy", "https://www.netacad.com/", "Networking and cybersecurity courses."),
            ("Fortinet Training Institute", "https://www.fortinet.com/training-certification", "Security training."),
        ],
        "IT Support Specialist": [
            ("Microsoft Learn", "https://learn.microsoft.com/training/", "IT and technical courses."),
            ("Cisco Networking Academy", "https://www.netacad.com/", "Networking and computer fundamentals."),
            ("IBM SkillsBuild", "https://skillsbuild.org/", "Free technology courses."),
            ("Google IT Support Certificate", "https://www.coursera.org/professional-certificates/google-it-support", "Professional certificate; check subscription fees."),
        ],
        "Web Developer": [
            ("MDN Web Docs", "https://developer.mozilla.org/en-US/docs/Learn", "HTML, CSS, JavaScript and web-development guides."),
            ("freeCodeCamp", "https://www.freecodecamp.org/learn/", "Free interactive coding lessons and projects."),
            ("W3Schools", "https://www.w3schools.com/", "Beginner-friendly web-development tutorials."),
        ],
        "Web Designer": [
            ("MDN Web Docs", "https://developer.mozilla.org/en-US/docs/Learn", "Learn HTML, CSS and responsive web basics."),
            ("Figma Learn", "https://help.figma.com/hc/en-us/categories/360002051613-Learn-design", "Design and prototyping learning resources."),
        ],
        "Software Tester": [
            ("ISTQB", "https://www.istqb.org/", "Software-testing syllabus and certification information."),
            ("Ministry of Testing", "https://www.ministryoftesting.com/", "Testing articles, community and learning resources."),
        ],
        "Business Analyst": [
            ("Microsoft Learn", "https://learn.microsoft.com/training/", "Excel, data and business-technology learning."),
            ("Microsoft Support – Excel", "https://support.microsoft.com/excel", "Excel help and tutorials."),
            ("SQLBolt", "https://sqlbolt.com/", "Interactive SQL lessons."),
        ],
        "Marketing Executive": [
            ("Google Skillshop", "https://skillshop.withgoogle.com/", "Google tools and digital-marketing training."),
            ("HubSpot Academy", "https://academy.hubspot.com/", "Free marketing and content courses."),
        ],
        "HR Executive": [
            ("AIHR", "https://www.aihr.com/", "Human-resources learning and career resources; check course fees."),
            ("SHRM", "https://www.shrm.org/", "HR knowledge, professional resources and certification information."),
        ],
        "Content Writer": [
            ("HubSpot Academy", "https://academy.hubspot.com/", "Content marketing and writing courses."),
            ("Google Search Central", "https://developers.google.com/search/docs/fundamentals/creating-helpful-content", "Guidance on creating useful web content."),
        ],
        "Journalist": [
            ("Reuters Training", "https://www.reuters.com/", "News and reporting reference material."),
            ("UNESCO – Journalism", "https://www.unesco.org/en/journalism", "Journalism, media literacy and related resources."),
        ],
        "Teacher": [
            ("DIKSHA", "https://diksha.gov.in/", "Digital learning resources for teachers and students in India."),
            ("SWAYAM", "https://swayam.gov.in/", "Online courses from Indian institutions."),
        ],
        "Tutor": [
            ("DIKSHA", "https://diksha.gov.in/", "Learning materials and teaching resources."),
            ("SWAYAM", "https://swayam.gov.in/", "Online courses to strengthen subject knowledge."),
        ],
        "Lecturer": [
            ("UGC", "https://www.ugc.gov.in/", "Official higher-education regulations and notices."),
            ("SWAYAM", "https://swayam.gov.in/", "University-level online courses."),
        ],
        "Data Entry Specialist": [
            ("Microsoft Support – Excel", "https://support.microsoft.com/excel", "Excel tutorials and help."),
            ("GCFGlobal – Computer Basics", "https://edu.gcfglobal.org/en/subjects/computers/", "Beginner computer and office-skills lessons."),
        ],
        "Administrative Assistant": [
            ("Microsoft Support", "https://support.microsoft.com/", "Word, Excel, Outlook and office-productivity help."),
            ("GCFGlobal – Computer Basics", "https://edu.gcfglobal.org/en/subjects/computers/", "Beginner computer and office-skills lessons."),
        ],
    }

    default_resources = [
        ("SWAYAM", "https://swayam.gov.in/", "Online courses from Indian institutions."),
        ("National Digital Library of India", "https://ndl.iitkgp.ac.in/", "Digital learning and reference materials."),
        ("NPTEL", "https://nptel.ac.in/", "Courses and learning materials from Indian institutes."),
    ]

    selected_resources = resources.get(selected_career, default_resources)

    for index, (name, url, description) in enumerate(selected_resources, start=1):
        with st.container(border=True):
            st.markdown(f"**{index}. {name}**")
            st.caption(description)
            st.markdown(f"[Visit resource]({url})")

    st.info(
        "Note: CareerCompass AI links to external learning and reference resources. "
        "Fees, course access, certificates and eligibility are controlled by each provider. "
        "For legal study, use official legislation and court websites when checking the law."
    )
