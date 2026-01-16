import streamlit as st
import pandas as pd
import os

# ---------------- BASIC SETUP ----------------
st.set_page_config(page_title="Campus WasteWise", layout="centered")

DATA_PATH = "data/compliance_log.csv"
RULES_PATH = "data/local_waste_rules.txt"

# Ensure CSV exists
if not os.path.exists(DATA_PATH):
    with open(DATA_PATH, "w") as f:
        f.write("item,waste_category,location,followed_rule\n")

# ---------------- LOAD LOCAL RULES (RAG STYLE) ----------------
def load_rules():
    with open(RULES_PATH, "r") as file:
        return file.read()

rules_text = load_rules()

# ---------------- WASTE CLASSIFICATION LOGIC ----------------
def classify_waste(item):
    item = item.lower()

    if any(x in item for x in ["food", "leftover", "pizza", "banana", "apple"]):
        return "Wet Waste"
    elif any(x in item for x in ["plastic", "bottle", "wrapper", "can"]):
        return "Dry Waste"
    elif any(x in item for x in ["battery", "charger", "mobile", "electronic"]):
        return "E-Waste"
    elif any(x in item for x in ["glass", "jar"]):
        return "Dry Waste"
    else:
        return "General Waste"

# ---------------- LOG COMPLIANCE ----------------
def log_compliance(item, category, location, followed):
    df = pd.read_csv(DATA_PATH)
    new_row = {
        "item": item,
        "waste_category": category,
        "location": location,
        "followed_rule": followed
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(DATA_PATH, index=False)

# ---------------- APP TITLE ----------------
st.title("🌱 Campus WasteWise")
st.subheader("AI-guided Waste Segregation for Sustainable Campuses")

st.markdown("---")

# ================= USER SECTION =================
st.header("🧍 Waste Segregation Assistant")

item = st.text_input("Enter the waste item (e.g., used pizza box)")
location = st.selectbox(
    "Where are you disposing this?",
    ["Canteen", "Hostel", "Academic Block", "Library", "Other"]
)

if st.button("Get Segregation Guidance"):
    if item.strip() == "":
        st.warning("Please enter a waste item.")
    else:
        category = classify_waste(item)

        st.success(f"**Waste Category:** {category}")

        st.markdown("### 📜 Local Waste Rules")
        st.info(rules_text)

        st.markdown("### ♻ Sustainability Tip")
        st.write("Reduce waste by choosing reusable alternatives whenever possible.")

        followed = st.radio(
            "Did you follow the segregation guidance?",
            ["Yes", "No"]
        )

        if st.button("Submit Response"):
            log_compliance(item, category, location, followed)
            st.success("Thank you! Your response has been recorded anonymously.")

# ================= ADMIN LOGIN =================
st.markdown("---")
st.header("🔐 Admin Login (College Authority)")

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

admin_user = st.text_input("Admin Username")
admin_pass = st.text_input("Admin Password", type="password")

if st.button("Login as Admin"):
    if admin_user == "admin" and admin_pass == "campus123":
        st.session_state.admin_logged_in = True
        st.success("Admin login successful")
    else:
        st.error("Invalid credentials")

# ================= ADMIN DASHBOARD =================
st.markdown("---")
st.header("📊 Sustainability Compliance Dashboard")

if st.session_state.admin_logged_in:
    df = pd.read_csv(DATA_PATH)

    if df.empty:
        st.warning("No compliance data available yet.")
    else:
        st.subheader("Rule Compliance Overview")
        st.bar_chart(df["followed_rule"].value_counts())

        st.subheader("Waste Categories Logged")
        st.bar_chart(df["waste_category"].value_counts())

        st.subheader("Disposal Locations")
        st.bar_chart(df["location"].value_counts())

        if st.button("Logout Admin"):
            st.session_state.admin_logged_in = False
            st.success("Logged out successfully")

else:
    st.info("Admin access required to view dashboard.")
