import streamlit as st
import pdfplumber
import pyttsx3

st.set_page_config(page_title="Interview AI", layout="centered")

# ---------- UI ----------
st.markdown("""
<style>
.block-container { padding-top: 1rem !important; }
header {visibility: hidden;}
footer {visibility: hidden;}

.stApp {
    background: linear-gradient(135deg, #e3f2fd, #ffffff);
}

html, body, [class*="css"] {
    color: #1a1a1a !important;
    font-family: 'Segoe UI', sans-serif;
}

.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: #0A2540;
}

.subtitle {
    text-align: center;
    color: #555;
    margin-bottom: 20px;
}

.stButton>button {
    background: #007BFF;
    color: white;
    border-radius: 8px;
    height: 42px;
    font-size: 15px;
    font-weight: 600;
    border: none;
}

.stButton>button:hover {
    background: #0056b3;
}

textarea {
    background: #f8f9fa !important;
    color: black !important;
    border-radius: 8px !important;
}

.question-box {
    background: white;
    padding: 15px;
    border-radius: 10px;
    border-left: 4px solid #007BFF;
    margin-bottom: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.05);
}

.score-box {
    background: #28a745;
    padding: 10px;
    border-radius: 8px;
    color: white;
    text-align: center;
    font-weight: 600;
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown("<div class='title'>Interview AI Assistant</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Practice smarter. Perform better.</div>", unsafe_allow_html=True)

# ---------- SESSION ----------
if "questions" not in st.session_state:
    st.session_state.questions = []

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

# ---------- INPUT ----------
uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

# SUCCESS MESSAGE
if uploaded_file is not None:
    st.success("✅ Resume uploaded successfully!")

role = st.selectbox(
    "Select Job Role",
    ["Software Developer", "Java Developer", "Python Developer", "IoT Engineer"]
)

# ---------- EXTRACT ----------
if uploaded_file is not None:
    with pdfplumber.open(uploaded_file) as pdf:
        text = ""
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()
    st.session_state.resume_text = text

# ---------- GENERATE ----------
if st.button("Generate Interview Questions"):

    if uploaded_file is None:
        st.warning("Please upload a resume first.")
    else:
        text_lower = st.session_state.resume_text.lower()
        questions = []

        # ROLE-BASED QUESTIONS
        if role == "Java Developer":
            questions.extend([
                "Explain JVM architecture.",
                "Difference between interface and abstract class.",
                "What is multithreading in Java?",
                "Explain exception handling in Java.",
                "How does garbage collection work in Java?"
            ])

        elif role == "Python Developer":
            questions.extend([
                "Explain Python OOP concepts.",
                "What are decorators in Python?",
                "Difference between list and tuple.",
                "What is lambda function?",
                "Explain Python memory management."
            ])

        elif role == "IoT Engineer":
            questions.extend([
                "Explain IoT architecture.",
                "What protocols did you use in IoT?",
                "What is MQTT protocol?",
                "Explain working of sensors in IoT.",
                "What are challenges in IoT systems?"
            ])

        else:  # Software Developer
            questions.extend([
                "Explain SDLC.",
                "What are design patterns?",
                "Difference between frontend and backend.",
                "What is REST API?",
                "Explain debugging process."
            ])

        # RESUME-BASED QUESTIONS
        if "project" in text_lower:
            questions.extend([
                "Explain your project in detail.",
                "What challenges did you face?",
                "How did you solve those challenges?"
            ])

        # COMMON QUESTION
        questions.append("Tell me about yourself.")

        st.session_state.questions = questions

# ---------- QUESTIONS ----------
if st.session_state.questions:

    st.subheader("Interview Questions")

    engine = pyttsx3.init()

    for i, q in enumerate(st.session_state.questions):

        st.markdown(f"""
        <div class='question-box'>
        <b>Q{i+1}:</b> {q}
        </div>
        """, unsafe_allow_html=True)

        engine.say(q)
        engine.runAndWait()

        st.caption("Tip: Press Windows + H for voice typing")

        answer = st.text_area(f"Your Answer for Q{i+1}", key=f"input_{i}")

        if st.button(f"Submit Answer {i+1}", key=f"btn_{i}"):

            if answer:
                st.write("Your Answer:", answer)

                score = 0
                feedback = []

                if len(answer) > 20:
                    score += 2
                else:
                    feedback.append("Answer is too short")

                if "example" in answer.lower():
                    score += 2
                else:
                    feedback.append("Add examples")

                if len(answer.split()) > 10:
                    score += 2
                else:
                    feedback.append("Add more details")

                st.markdown(f"""
                <div class='score-box'>
                Score: {score}/6
                </div>
                """, unsafe_allow_html=True)

                if feedback:
                    st.warning("Suggestions:")
                    for f in feedback:
                        st.write("•", f)
                else:
                    st.success("Great answer!")