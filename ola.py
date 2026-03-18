import streamlit as st

# ---------------- CONFIG ----------------
st.set_page_config(page_title="B.Tech Learning App", layout="wide")

# ---------------- DARK THEME ----------------
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- DATA (GLOBAL) ----------------
data = {
    "DSA": {
        "Stack": "Stack follows LIFO (Last In First Out).",
        "Queue": "Queue follows FIFO (First In First Out).",
        "Array": "Array stores elements in contiguous memory."
    },
    "DBMS": {
        "SQL": "SQL is used to manage databases.",
        "Normalization": "Reduces redundancy."
    },
    "Operating Systems": {
        "Process": "Program in execution.",
        "Threads": "Lightweight processes."
    },
    "C Programming": {
        "Variables": "Used to store data values.",
        "Loops": "Used for repetition (for, while).",
        "Functions": "Reusable blocks of code.",
        "Pointers": "Stores memory address."
    },
    "Java": {
        "OOP": "Object Oriented Programming concepts.",
        "Classes": "Blueprint for objects.",
        "Inheritance": "Acquire properties from parent.",
        "Exception Handling": "Handle runtime errors."
    },
    "Python": {
        "Variables": "No need to declare type.",
        "Loops": "for and while loops.",
        "Functions": "Defined using def keyword.",
        "Lists": "Collection of items."
    }
}

# ---------------- MENU ----------------
menu = st.sidebar.radio("📌 Navigation", 
["Home", "Subjects", "Search", "Quiz", "Progress", "Bug Hunter"])

# ---------------- HOME ----------------
if menu == "Home":
    st.title("🎓 B.Tech Offline Learning App")
    st.write("Learn anytime without internet 📚")

# ---------------- SUBJECTS ----------------
elif menu == "Subjects":
    st.header("📚 Subjects")

    subject = st.selectbox("Choose Subject", list(data.keys()))
    topic = st.selectbox("Select Topic", list(data[subject].keys()))

    st.subheader(topic)
    st.write(data[subject][topic])

    # -------- CODE EXAMPLES --------
    if subject == "C Programming" and topic == "Loops":
        st.code("""for(int i=0;i<5;i++){
    printf("%d", i);
}""")

    if subject == "Java" and topic == "Classes":
        st.code("""class Student {
    int id;
    String name;
}""")

    if subject == "Python" and topic == "Lists":
        st.code("""list = [1,2,3,4]
print(list)""")

# ---------------- SEARCH ----------------
elif menu == "Search":
    st.header("🔍 Search")

    query = st.text_input("Search topic:")

    if query:
        found = False
        results = []

        for subject in data:
            for topic in data[subject]:
                if query.lower() in topic.lower():
                    found = True
                    results.append((topic, subject))

        if results:
            st.subheader("Results:")
            for topic, subject in results:
                st.markdown(f"### {topic} ({subject})")
                st.write(data[subject][topic])
        else:
            st.error("No matching topic found")

# ---------------- QUIZ ----------------
elif menu == "Quiz":
    st.header("🧠 Quiz")

    score = 0

    q1 = st.radio("1. What is LIFO?", ["Stack", "Queue"])
    q2 = st.radio("2. Java is?", ["Programming Language", "Database"])
    q3 = st.radio("3. Python uses?", ["Indentation", "Brackets"])

    if st.button("Submit"):
        if q1 == "Stack":
            score += 1
        if q2 == "Programming Language":
            score += 1
        if q3 == "Indentation":
            score += 1

        st.success(f"Score: {score}/3")

# ---------------- PROGRESS ----------------
elif menu == "Progress":
    st.header("📊 Progress")

    progress = st.slider("Your Progress", 0, 100, 50)
    st.progress(progress)

# ---------------- BUG HUNTER ----------------
elif menu == "Bug Hunter":
    st.header("🐞 Bug Hunter Game")

    if "score" not in st.session_state:
        st.session_state.score = 0

    code = st.text_area("Fix this code:",
"""int a = 10
System.out.println(a)
""")

    if st.button("Check Code"):
        if "int a = 10;" in code and "System.out.println(a);" in code:
            st.session_state.score += 10
            st.success("✅ Correct!")
        else:
            st.error("❌ Try again")

    st.write("⭐ Score:", st.session_state.score)