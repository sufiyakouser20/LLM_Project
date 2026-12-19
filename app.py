
import streamlit as st 
from groq import Groq
st.set_page_config(page_title = "MY_OWN_LLM" , layout = "centered")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Page", ["Page Info", "Profile"])

if page == "Page Info":
    st.sidebar.header("About the Project")
    st.sidebar.write("Project: AI Interview Assistant")
    st.sidebar.write("This application helps students prepare for interviews by generating frequently asked interview questions with answers based on job role and difficulty level.")

    st.sidebar.subheader("Technologies Used")
    st.sidebar.write("1. Python")
    st.sidebar.write("2. Streamlit")
    st.sidebar.write("3. Groq API")
    st.sidebar.write("4. GitHub")

    st.sidebar.subheader("Features")
    st.sidebar.write("- Job role selection")
    st.sidebar.write("- Difficulty selection")
    st.sidebar.write("- Model selection")
    st.sidebar.write("- Customizable number of questions")

elif page == "Profile":
    st.sidebar.header("My Profile")
    st.sidebar.write("Name: Sufiya Kouser")
    st.sidebar.write("USN: 1SV24AI044")
    st.sidebar.write("College: Shridevi Institute of Engineering and Technology")
    st.sidebar.write("Department: AI & ML")
    st.sidebar.write("Semester: 5th SEM")
    st.sidebar.write("SGPA: 8.2")

    st.sidebar.subheader("Technical Skills")
    st.sidebar.write("- C")
    st.sidebar.write("- Python")
    st.sidebar.write("- Web Development")
    st.sidebar.write("- DBMS")
    st.sidebar.write("- Data Structures")

    st.sidebar.subheader("Projects")
    st.sidebar.write("1. RetinaRisk AI")
    st.sidebar.write("2. NEXUS – RAG-Based AI Chatbot")
    st.sidebar.write("3. ResumeAI")

    st.sidebar.subheader("Hobbies")
    st.sidebar.write("- Riding a bike")
    st.sidebar.write("- Reading novels")

st.title("AI interview Assistant")
st.caption("Launched by Sufiya Kouser")
st.caption("this apllication wil give you QnA")   
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"]) 
mymodel = st.selectbox("model",["openai/gpt-oss-120b","openai/gpt-oss-20b"])
questions = st.slider("Number of Interview Questions", 1, 10, 5)
key = st.secrets['GROQ_API_KEY']
prompt = "Give " + str(questions) + " Frequently asked interview questions with answers for the job role " + role + " with " + difficulty + " difficulty level"
client = Groq(api_key=key)
if st.button("Generate"):
    response = client.chat.completions.create(
        model=mymodel,
        messages=[
            {
                "role": "system",
                "content": "You are an expert and experienced technical interviewer",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.3,
    )
    st.write(response.choices[0].message.content)
st.caption("Powered by Github and Streamlit")
