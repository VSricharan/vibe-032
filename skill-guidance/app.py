import requests
import streamlit as st

# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Personalized Skill Guidance System",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Personalized Skill Guidance System")
st.write(
    "A career-oriented personalized learning platform combining "
    "rule-based recommendations with AI-powered career guidance."
)

# --------------------------------------------------
# User Inputs
# --------------------------------------------------
interest = st.selectbox(
    "Choose your area of interest",
    [
        "Programming",
        "Web Development",
        "Data Science",
        "UI/UX Design",
        "Business & Marketing"
    ]
)

level = st.radio(
    "Select your current skill level",
    ["Beginner", "Intermediate", "Advanced"]
)

goal = st.selectbox(
    "Select your career goal",
    [
        "Get a Job",
        "Freelancing",
        "Higher Studies",
        "Startup"
    ]
)

# --------------------------------------------------
# Rule-Based Logic
# --------------------------------------------------
skill_map = {
    "Programming": {
        "Beginner": ["Python Basics", "Problem Solving", "Git & GitHub"],
        "Intermediate": ["Data Structures", "OOP", "REST APIs"],
        "Advanced": ["System Design", "Competitive Programming", "Open Source"]
    },
    "Web Development": {
        "Beginner": ["HTML", "CSS", "JavaScript"],
        "Intermediate": ["React", "Backend Basics", "Databases"],
        "Advanced": ["Full Stack Projects", "Performance", "Deployment"]
    },
    "Data Science": {
        "Beginner": ["Python", "Statistics", "Excel"],
        "Intermediate": ["Pandas", "NumPy", "Visualization"],
        "Advanced": ["Machine Learning", "Model Evaluation", "Projects"]
    },
    "UI/UX Design": {
        "Beginner": ["Design Principles", "Figma", "Color Theory"],
        "Intermediate": ["User Research", "Wireframes", "Prototypes"],
        "Advanced": ["Design Systems", "Usability Testing", "Portfolio"]
    },
    "Business & Marketing": {
        "Beginner": ["Marketing Basics", "Communication", "Excel"],
        "Intermediate": ["Digital Marketing", "SEO", "Analytics"],
        "Advanced": ["Growth Strategy", "Branding", "Leadership"]
    }
}

# --------------------------------------------------
# Rule-Based Output
# --------------------------------------------------
if st.button("Get Rule-Based Recommendations"):
    st.subheader("📌 Skill Recommendations")
    for skill in skill_map[interest][level]:
        st.write(f"✅ {skill}")

# --------------------------------------------------
# AI Section
# --------------------------------------------------
st.divider()
st.subheader("🤖 AI Career Guidance (Powered by Groq LLaMA 3.1)")

if st.button("Get AI Career Advice"):
    with st.spinner("🤖 AI is thinking..."):
        payload = {
            "interest": interest,
            "level": level,
            "goal": goal
        }
        
        try:
            # First, check if backend is running
            health_check = requests.get("http://127.0.0.1:8000/", timeout=5)
            
            if health_check.status_code != 200:
                st.error("⚠️ Backend is running but not healthy")
                st.json(health_check.json())
            else:
                # Now make the AI request
                response = requests.post(
                    "http://127.0.0.1:8000/ai-guidance",
                    json=payload,
                    timeout=30
                )
                
                data = response.json()
                
                if data.get("success"):
                    st.success("✅ AI-generated Guidance")
                    st.markdown(data["advice"])
                    st.caption(f"Powered by {data.get('model', 'Groq AI')}")
                else:
                    st.error("❌ AI failed — backend error")
                    st.json(data)
                    
                    # Show helpful error message
                    if "error" in data:
                        st.warning("**Possible issues:**")
                        st.write("- Check if GROQ_API_KEY is valid in .env file")
                        st.write("- Verify your Groq API quota/limits")
                        st.write("- Check internet connection")
                        
        except requests.exceptions.ConnectionError:
            st.error("❌ Backend is not reachable")
            st.warning("**To fix:**")
            st.code("cd backend\npython -m uvicorn main:app --reload", language="bash")
            st.write("Make sure the backend server is running on port 8000")
            
        except requests.exceptions.Timeout:
            st.error("⏱️ Request timed out - backend is too slow")
            
        except Exception as e:
            st.error("❌ Unexpected error occurred")
            st.code(str(e))