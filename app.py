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

    st.sidebar.subheader("Hobbies")
    st.sidebar.write("- Riding a bike")
    st.sidebar.write("- Reading novels")
