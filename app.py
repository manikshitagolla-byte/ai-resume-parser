import streamlit as st
import re
import PyPDF2

# Page Configuration
st.set_page_config(page_title="AI Resume Parser", page_icon="📄", layout="wide")

# Title
st.title("📄 AI Resume Parser")
st.write("Upload a PDF resume and extract candidate information automatically.")

# Upload Resume
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    # Read PDF
    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    # Email Extraction
    email = re.findall(r"[\w\.-]+@[\w\.-]+", text)

    # Phone Extraction
    phone = re.findall(r"(\+?\d[\d\s\-\(\)]{8,}\d)", text)

    # Name Extraction
    lines = text.split("\n")

    name = "Not Found"

    for line in lines:
        line = line.strip()

        if len(line.split()) >= 2 and len(line.split()) <= 4:
            name = line
            break

    # Skills Extraction
    skills_list = [
        "Python",
        "Java",
        "C++",
        "Machine Learning",
        "Data Analytics",
        "SQL",
        "TensorFlow",
        "PyTorch",
        "Power BI",
        "Excel",
        "Data Science",
        "Artificial Intelligence",
        "Deep Learning",
        "NLP",
        "MS Office",
        "Word",
        "PowerPoint",
    ]

    found_skills = []

    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    # Education Extraction
    education_keywords = [
        "B.Tech",
        "Bachelor of Technology",
        "B.E",
        "Bachelor of Engineering",
        "M.Tech",
        "MBA",
        "B.Sc",
        "M.Sc",
        "B.COM",
        "B.Com",
        "M.Com",
        "Bachelor",
        "Master",
        "Engineering",
        "Computer Science",
        "Information Technology",
        "Electronics",
        "Mechanical",
        "Civil",
        "Commerce",
    ]

    education = []

    for edu in education_keywords:
        if edu.lower() in text.lower():
            education.append(edu)

    education = list(set(education))

    # Experience Extraction
    experience_keywords = [
        "Intern",
        "Internship",
        "Project",
        "Sales Executive",
        "Area Sales Manager",
        "Retail Sales Officer",
        "Marketing",
        "Developer",
        "Software Engineer",
        "Data Analyst",
        "Data Scientist",
    ]

    experience = []

    for exp in experience_keywords:
        if exp.lower() in text.lower():
            experience.append(exp)

    experience = list(set(experience))

    # Display Results
    st.success("✅ Resume Parsed Successfully")

    st.subheader("👤 Name")
    st.write(name)

    st.subheader("📧 Email")
    st.write(email if email else "Not Found")

    st.subheader("📱 Phone")
    st.write(phone if phone else "Not Found")

    st.subheader("💻 Skills")
    st.write(found_skills if found_skills else "No matching skills found")

    st.subheader("🎓 Education")
    st.write(education if education else "Not Found")

    st.subheader("💼 Experience")
    st.write(experience if experience else "Not Found")

    with st.expander("📄 View Resume Text"):
        st.write(text)

else:
    st.info("Please upload a PDF resume to begin.")
