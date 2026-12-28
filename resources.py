
import streamlit as st


def show_resources(selected_career):

    st.markdown("### 🌐 Official Online Learning Platforms")
    st.write(
        "Choose a course, learn online and explore available "
        "certificates or digital credentials."
    )

    resources = {
        "Cybersecurity Analyst": [
            (
                "Microsoft Learn – Cybersecurity Fundamentals",
                "https://learn.microsoft.com/training/paths/describe-basic-concepts-of-cybersecurity/",
                "Beginner | Free learning path"
            ),
            (
                "IBM SkillsBuild – Cybersecurity",
                "https://skillsbuild.org/learning-catalog?topic=security",
                "Free courses | Digital credentials on eligible courses"
            ),
            (
                "Cisco – Introduction to Cybersecurity",
                "https://www.netacad.com/courses/introduction-to-cybersecurity",
                "Free | Beginner | Digital badge"
            ),
            (
                "Fortinet Training Institute",
                "https://www.fortinet.com/training-certification",
                "Free self-paced cybersecurity training"
            ),
            (
                "Google Cybersecurity Certificate",
                "https://www.coursera.org/professional-certificates/google-cybersecurity",
                "Professional certificate | Paid subscription"
            ),
            (
                "TryHackMe",
                "https://tryhackme.com/",
                "Practical cybersecurity learning"
            ),
            (
                "ISC2 Certified in Cybersecurity",
                "https://www.isc2.org/certifications/cc",
                "Entry-level professional certification"
            ),
        ],

        "Cyber Forensics Analyst": [
            (
                "IBM SkillsBuild",
                "https://skillsbuild.org/learning-catalog?topic=security",
                "Cybersecurity and digital skills"
            ),
            (
                "Microsoft Learn",
                "https://learn.microsoft.com/training/",
                "Free technical learning"
            ),
            (
                "Cisco Networking Academy",
                "https://www.netacad.com/",
                "Networking and cybersecurity courses"
            ),
            (
                "Autopsy Digital Forensics",
                "https://www.autopsy.com/",
                "Digital forensics tool and learning"
            ),
            (
                "EC-Council",
                "https://www.eccouncil.org/",
                "Cybersecurity and forensic certifications"
            ),
            (
                "Fortinet Training",
                "https://www.fortinet.com/training-certification",
                "Security training"
            ),
        ],

        "IT Support Specialist": [
            (
                "Microsoft Learn",
                "https://learn.microsoft.com/training/",
                "IT and technical courses"
            ),
            (
                "Cisco Networking Academy",
                "https://www.netacad.com/",
                "Networking and computer fundamentals"
            ),
            (
                "IBM SkillsBuild",
                "https://skillsbuild.org/",
                "Free technology courses"
            ),
            (
                "Google IT Support Certificate",
                "https://www.coursera.org/professional-certificates/google-it-support",
                "Professional certificate | Paid subscription"
            ),
            (
                "CompTIA",
                "https://www.comptia.org/",
                "IT support certifications"
            ),
        ],

        "Security Specialist": [
            (
                "Microsoft Security Learning",
                "https://learn.microsoft.com/training/browse/?products=security",
                "Security learning paths"
            ),
            (
                "IBM SkillsBuild",
                "https://skillsbuild.org/learning-catalog?topic=security",
                "Cybersecurity courses"
            ),
            (
                "Cisco Networking Academy",
                "https://www.netacad.com/catalogs/learn/cybersecurity",
                "Cybersecurity courses"
            ),
            (
                "Fortinet Training Institute",
                "https://www.fortinet.com/training-certification",
                "Security training"
            ),
            (
                "ISC2",
                "https://www.isc2.org/",
                "Professional security certifications"
            ),
        ],
    }

    default_resources = [
        (
            "Microsoft Learn",
            "https://learn.microsoft.com/training/",
            "Free technology courses"
        ),
        (
            "IBM SkillsBuild",
            "https://skillsbuild.org/",
            "Free professional courses"
        ),
        (
            "Cisco Networking Academy",
            "https://www.netacad.com/",
            "Free IT and networking courses"
        ),
        (
            "Coursera",
            "https://www.coursera.org/",
            "Online courses and certificates"
        ),
        (
            "Google Career Certificates",
            "https://grow.google/certificates/",
            "Professional career courses"
        ),
    ]

    selected_resources = resources.get(
        selected_career,
        default_resources
    )

    for index, (course, url, description) in enumerate(
        selected_resources, start=1
    ):
        with st.container(border=True):
            st.markdown(f"**{index}. {course}**")
            st.caption(description)

            st.link_button(
                "🔗 Visit Course / Enrol Now",
                url,
                use_container_width=True
            )

    st.info(
        "Note: Course fees, enrolment requirements and "
        "certificate eligibility depend on the provider and course. "
        "CareerCompass AI does not issue these external certificates."
    )
