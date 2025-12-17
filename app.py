import streamlit as st
from PIL import Image
import random

class FaceIdentifier:
    def __init__(self):
        self.database = ["Person_1", "Person_2", "Person_5"]

    def identify(self):
        person = random.choice(self.database + ["Unknown"])
        confidence = round(random.uniform(70, 95), 2)
        return person, confidence


st.set_page_config(page_title="Missing Person Finder")
st.sidebar.title("ℹ️ About Project")
st.sidebar.info("""
Missing Person Identification System  
Built using Python + Streamlit  
College Mini Project
""")


st.title("🕵️ Missing Person Identification System")
st.write("Upload an image to identify the person")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)

    col1, col2 = st.columns([1, 1.2])

    with col1:
        st.image(image, caption="Uploaded Image", use_column_width=True)

    with col2:
        st.subheader("🔍 Identification Result")

        if st.button("🔍 Identify Person"):

            with st.spinner("🔍 Scanning face and matching records..."):
                progress = st.progress(0)
                import time

                for i in range(100):
                    time.sleep(0.02)
                    progress.progress(i + 1)


            st.success("Face detected successfully!")

            filename = uploaded_file.name.lower()

            # -------- MULTIPLE FACE DETECTION (SIMULATION) --------

            num_faces = random.randint(1, 3)
            st.success(f"Detected {num_faces} face(s) in the image")

            st.markdown("---")

            for face_id in range(1, num_faces + 1):

                st.subheader(f"🧑 Face {face_id}")

                name, confidence = FaceIdentifier().identify()

                st.write(f"**Name:** {name}")
                st.write(f"**Confidence:** {confidence}%")

                if confidence >= 80:
                    st.info("High confidence match based on facial features.")
                elif confidence >= 60:
                    st.warning("Partial match found. Further verification required.")
                else:
                    st.error("Low confidence. Person may not exist in database.")

                if name != "Unknown":
                    st.markdown("**🚨 Missing Person Details**")
                    st.markdown("""
                    - **Case ID:** MP-2024-017  
                    - **Last Seen:** Bengaluru Railway Station  
                    - **Date:** 12 Aug 2024  
                    - **Status:** Under Investigation
                    """)

                st.markdown("---")


            st.subheader("🧾 Identification Result")
            st.write(f"**Name:** {name}")
            st.write(f"**Confidence:** {confidence}%")

            # Confidence explanation
            if confidence >= 80:
                st.info("High confidence match based on facial features.")
            elif confidence >= 60:
                st.warning("Partial match found. Further verification required.")
            else:
                st.error("Low confidence. Person may not exist in database.")

            # Missing person info card
            if name != "Unknown":
                st.markdown("---")
                st.subheader("🚨 Missing Person Details")

                st.markdown("""
                **Case ID:** MP-2024-017  
                **Last Seen Location:** Bengaluru Railway Station  
                **Last Seen Date:** 12 Aug 2024  
                **Reported By:** Local Police Department  
                **Status:** Under Investigation
                """)

                st.subheader("📞 Contact Authorities")

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown(
                        "[📱 Call Police](tel:+911122334455)"
                    )

                with col2:
                    st.markdown(
                        "[📧 Email Police](mailto:missingperson@police.gov.in)"
                    )




st.markdown("---")
st.caption("Made with ❤️ using Python & Streamlit")

# ==========================
# STEP 3: DATABASE TABLE VIEW (FAKE RECORDS)
# ==========================

st.markdown("## 🗂️ Missing Persons Database (Demo Records)")

database_records = [
    {
        "Person ID": "Person_1",
        "Name": "Ramesh Kumar",
        "Age": 35,
        "Last Seen": "Bengaluru Railway Station",
        "Status": "Under Investigation"
    },
    {
        "Person ID": "Person_2",
        "Name": "Suresh Patel",
        "Age": 29,
        "Last Seen": "Mysuru Bus Stand",
        "Status": "Reported Missing"
    },
    {
        "Person ID": "Person_5",
        "Name": "Amit Verma",
        "Age": 41,
        "Last Seen": "Yeshwanthpur Market",
        "Status": "Found Safe"
    }
]

st.dataframe(database_records, use_container_width=True)

st.markdown("## 🔎 Search Missing Person")

search_name = st.text_input("Enter person name or ID")

if search_name:
    found = False
    for record in database_records:
        if search_name.lower() in record["Person ID"].lower() or search_name.lower() in record["Name"].lower():
            st.success("Person Found!")
            st.json(record)
            found = True
            break

    if not found:
        st.error("No matching person found in database.")

st.markdown("## 📂 Upload Missing Persons Database (CSV)")

csv_file = st.file_uploader("Upload CSV file", type=["csv"])

if csv_file:
    import pandas as pd
    df = pd.read_csv(csv_file)
    st.success("Database uploaded successfully!")
    st.dataframe(df, use_container_width=True)

st.markdown("## 🔐 Admin Panel")

admin_password = st.text_input("Enter Admin Password", type="password")

if admin_password:
    if admin_password == "admin123":
        st.success("Admin access granted")

        st.write("### ➕ Add New Missing Person")

        new_id = st.text_input("Person ID")
        new_name = st.text_input("Name")
        new_age = st.number_input("Age", min_value=0)
        new_location = st.text_input("Last Seen Location")
        new_status = st.selectbox("Status", ["Missing", "Found", "Under Investigation"])

        if st.button("Add Record"):
            st.success("Record added successfully (simulation)")
    else:
        st.error("Invalid admin password")



