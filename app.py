# import streamlit as st 
# import pickle

# st.title("Student Placement Prediction")

# st.write("Enter the Studen's details;")

# cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=8.0)
# tenth = st.number_input("10th Percentage", min_value=0.0, max_value=100.0, value=88.0)
# twelfth = st.number_input("12th Percentage", min_value=0.0, max_value=100.0, value=86.0)
# backlogs = st.number_input("Backlogs", min_value=0, value=0)
# internships = st.number_input("Internships", min_value=0, value=1)
# projects = st.number_input("Projects", min_value=0, value=3)
# skills = st.number_input("Skills Score", min_value=0, value=8)
# aptitude = st.number_input("Aptitude Score", min_value=0, value=8)

# if st.button("Predict Placement"):
#     with open("Placement_model.pkl","rd") as file:
#         model=pickle.load(file)

#         new_student=[[
#             cgpa,
#             tenth,
#             twelfth,
#             backlogs,
#             internships,
#             projects,
#             skills,
#             aptitude
#         ]]

#         prediction=model.predict(new_student)

#         if prediction[0]==1:
#             st.success("🎉 Student is likely to be PLACED")
#         else:
#             st.error("Student is likely NOT to be PLACED")
# import streamlit as st
# import pickle
# import base64

# # -----------------------------------------
# # PAGE CONFIGURATION
# # -----------------------------------------
# st.set_page_config(
#     page_title="Student Placement Prediction",
#     page_icon="🎓",
#     layout="wide"
# )


# # -----------------------------------------
# # BACKGROUND IMAGE
# # -----------------------------------------
# def set_background(image_file):

#     with open(image_file, "rb") as file:
#         encoded_image = base64.b64encode(file.read()).decode()

#     st.markdown(
#         f"""
#         <style>

#         /* Full Background */
#         .stApp {{
#             background:
#                 linear-gradient(
#                     rgba(255,255,255,0.25),
#                     rgba(255,255,255,0.25)
#                 ),
#                 url("data:image/jpg;base64,{encoded_image}");

#             background-size: cover;
#             background-position: center;
#             background-attachment: fixed;
#         }}

#         /* Remove default Streamlit top space */
#         .block-container {{
#             padding-top: 2rem;
#             padding-bottom: 2rem;
#         }}

#         /* Main Heading */
#         .main-title {{
#             text-align: center;
#             font-size: 48px;
#             font-weight: 800;
#             color: #172554;
#             text-shadow: 2px 2px 5px white;
#             margin-bottom: 5px;
#         }}

#         .subtitle {{
#             text-align: center;
#             font-size: 20px;
#             font-weight: 600;
#             color: #1e293b;
#             margin-bottom: 30px;
#         }}

#         /* Section headings */
#         .section-title {{
#             font-size: 25px;
#             font-weight: 700;
#             color: #172554;
#             margin-top: 10px;
#             margin-bottom: 15px;
#             text-shadow: 1px 1px 3px white;
#         }}

#         /* Input labels */
#         label {{
#             color: #172554 !important;
#             font-weight: 700 !important;
#             font-size: 16px !important;
#         }}

#         /* Input boxes */
#         div[data-baseweb="input"] {{
#             background-color: rgba(255,255,255,0.95) !important;
#             border-radius: 10px !important;
#             border: 2px solid #cbd5e1 !important;
#         }}

#         input {{
#             color: #111827 !important;
#             font-weight: 600 !important;
#         }}

#         /* Button */
#         .stButton > button {{
#             width: 100%;
#             height: 55px;
#             border-radius: 12px;
#             border: none;
#             background-color: #2563eb;
#             color: white;
#             font-size: 20px;
#             font-weight: 700;
#             margin-top: 20px;
#         }}

#         .stButton > button:hover {{
#             background-color: #1d4ed8;
#             color: white;
#         }}

#         /* Success message */
#         div[data-testid="stAlert"] {{
#             border-radius: 12px;
#             font-size: 18px;
#             font-weight: 600;
#         }}

#         /* Remove white background from Streamlit form area */
#         div[data-testid="stVerticalBlock"] {{
#             background: transparent;
#         }}

#         </style>
#         """,
#         unsafe_allow_html=True
#     )


# # -----------------------------------------
# # SET BACKGROUND
# # -----------------------------------------
# set_background("woman-8601818_1280.jpg")


# # -----------------------------------------
# # TITLE
# # -----------------------------------------
# st.markdown(
#     '<div class="main-title">🎓 Student Placement Prediction</div>',
#     unsafe_allow_html=True
# )

# st.markdown(
#     '<div class="subtitle">Predict whether a student is likely to be placed based on academic and skill information.</div>',
#     unsafe_allow_html=True
# )


# # -----------------------------------------
# # INPUT SECTION
# # -----------------------------------------
# st.markdown(
#     '<div class="section-title">📋 Enter Student Details</div>',
#     unsafe_allow_html=True
# )


# # First row
# col1, col2 = st.columns(2)

# with col1:
#     cgpa = st.number_input(
#         "CGPA",
#         min_value=0.0,
#         max_value=10.0,
#         value=8.0,
#         step=0.1
#     )

# with col2:
#     tenth = st.number_input(
#         "10th Percentage",
#         min_value=0.0,
#         max_value=100.0,
#         value=88.0,
#         step=0.1
#     )


# # Second row
# col3, col4 = st.columns(2)

# with col3:
#     twelfth = st.number_input(
#         "12th Percentage",
#         min_value=0.0,
#         max_value=100.0,
#         value=86.0,
#         step=0.1
#     )

# with col4:
#     backlogs = st.number_input(
#         "Backlogs",
#         min_value=0,
#         value=0,
#         step=1
#     )


# # Third row
# col5, col6 = st.columns(2)

# with col5:
#     internships = st.number_input(
#         "Internships",
#         min_value=0,
#         value=1,
#         step=1
#     )

# with col6:
#     projects = st.number_input(
#         "Projects",
#         min_value=0,
#         value=3,
#         step=1
#     )


# # Fourth row
# col7, col8 = st.columns(2)

# with col7:
#     skills = st.number_input(
#         "Skills Score",
#         min_value=0,
#         value=8,
#         step=1
#     )

# with col8:
#     aptitude = st.number_input(
#         "Aptitude Score",
#         min_value=0,
#         value=8,
#         step=1
#     )


# # -----------------------------------------
# # PREDICTION BUTTON
# # -----------------------------------------
# st.write("")

# if st.button("🔮 Predict Placement"):

#     try:

#         # Load trained model
#         with open("Placement_model.pkl", "rb") as file:
#             model = pickle.load(file)

#         # Student data
#         new_student = [[
#             cgpa,
#             tenth,
#             twelfth,
#             backlogs,
#             internships,
#             projects,
#             skills,
#             aptitude
#         ]]

#         # Prediction
#         prediction = model.predict(new_student)

#         # ---------------------------------
#         # RESULT
#         # ---------------------------------

#         st.markdown(
#             '<div class="section-title">📊 Prediction Result</div>',
#             unsafe_allow_html=True
#         )

#         if prediction[0] == 1:

#             st.success(
#                 "🎉 Student is likely to be PLACED!"
#             )

#         else:

#             st.error(
#                 "❌ Student is likely NOT to be PLACED."
#             )

#     except FileNotFoundError:

#         st.error(
#             "❌ Placement_model.pkl file was not found. "
#             "Please keep the model file in the same folder as app.py."
#         )

#     except Exception as e:

#         st.error(f"❌ Error: {e}")
import streamlit as st
import pickle
import base64

# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------
st.set_page_config(
    page_title="Student Placement Prediction",
    page_icon="🎓",
    layout="wide"
)


# -----------------------------------------
# BACKGROUND IMAGE
# -----------------------------------------
def set_background(image_file):

    with open(image_file, "rb") as file:
        encoded_image = base64.b64encode(file.read()).decode()

    st.markdown(
        f"""
        <style>

        /* =========================================
           FULL BACKGROUND - KEEP ORIGINAL
        ========================================= */
        .stApp {{
            background:
                linear-gradient(
                    rgba(255,255,255,0.25),
                    rgba(255,255,255,0.25)
                ),
                url("data:image/jpg;base64,{encoded_image}");

            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}


        /* =========================================
           STREAMLIT MAIN CONTAINER
        ========================================= */
        .block-container {{
            padding-top: 2rem;
            padding-bottom: 2rem;
        }}


        /* =========================================
           MAIN HEADING
        ========================================= */
        .main-title {{
            text-align: center;
            font-size: 48px;
            font-weight: 800;
            color: #172554;
            text-shadow: 2px 2px 5px white;
            margin-bottom: 5px;
        }}


        /* =========================================
           SUBTITLE
        ========================================= */
        .subtitle {{
            text-align: center;
            font-size: 20px;
            font-weight: 600;
            color: #1e293b;
            margin-bottom: 30px;
        }}


        /* =========================================
           SECTION HEADINGS
        ========================================= */
        .section-title {{
            font-size: 25px;
            font-weight: 700;
            color: #172554;
            margin-top: 10px;
            margin-bottom: 15px;
            text-shadow: 1px 1px 3px white;
        }}


        /* =========================================
           INPUT LABELS
        ========================================= */
        label {{
            color: #172554 !important;
            font-weight: 700 !important;
            font-size: 16px !important;
        }}


        /* =========================================
           NUMBER INPUT - WHITE FIELD ONLY
        ========================================= */

        /* Main number input box */
        div[data-testid="stNumberInput"] div[data-baseweb="input"] {{
            background-color: #ffffff !important;
            border: 2px solid #ffffff !important;
            border-radius: 10px !important;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15) !important;
        }}


        /* Actual input area */
        div[data-testid="stNumberInput"] input {{
            background-color: #ffffff !important;
            color: #111827 !important;
            -webkit-text-fill-color: #111827 !important;
            font-weight: 600 !important;
            font-size: 16px !important;
            opacity: 1 !important;
        }}


        /* Remove dark background from input */
        div[data-testid="stNumberInput"] div[data-baseweb="input"] > div {{
            background-color: #ffffff !important;
        }}


        /* =========================================
           PLUS / MINUS BUTTONS
        ========================================= */

        div[data-testid="stNumberInput"] button {{
            background-color: #ffffff !important;
            color: #172554 !important;
            border-left: 1px solid #d1d5db !important;
        }}


        div[data-testid="stNumberInput"] button:hover {{
            background-color: #f1f5f9 !important;
            color: #1d4ed8 !important;
        }}


        /* SVG icons inside + / - buttons */
        div[data-testid="stNumberInput"] button svg {{
            fill: #172554 !important;
            color: #172554 !important;
        }}


        /* =========================================
           INPUT FOCUS
        ========================================= */

        div[data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within {{
            border: 2px solid #2563eb !important;
            box-shadow:
                0 0 0 2px rgba(37, 99, 235, 0.15),
                0 2px 8px rgba(0, 0, 0, 0.15) !important;
        }}


        /* =========================================
           BUTTON
        ========================================= */
        .stButton > button {{
            width: 100%;
            height: 55px;
            border-radius: 12px;
            border: none;
            background-color: #2563eb;
            color: white;
            font-size: 20px;
            font-weight: 700;
            margin-top: 20px;
        }}


        .stButton > button:hover {{
            background-color: #1d4ed8;
            color: white;
        }}


        /* =========================================
           SUCCESS / ERROR MESSAGE
        ========================================= */
        div[data-testid="stAlert"] {{
            border-radius: 12px;
            font-size: 18px;
            font-weight: 600;
            background-color: #2563eb !important;
        }}


        /* =========================================
           REMOVE STREAMLIT WHITE BLOCKS
        ========================================= */
        div[data-testid="stVerticalBlock"] {{
            background: transparent;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


# -----------------------------------------
# SET BACKGROUND
# -----------------------------------------
set_background("woman-8601818_1280.jpg")


# -----------------------------------------
# TITLE
# -----------------------------------------
st.markdown(
    '<div class="main-title">🎓 Student Placement Prediction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Predict whether a student is likely to be placed based on academic and skill information.</div>',
    unsafe_allow_html=True
)


# -----------------------------------------
# INPUT SECTION
# -----------------------------------------
st.markdown(
    '<div class="section-title">📋 Enter Student Details</div>',
    unsafe_allow_html=True
)


# -----------------------------------------
# FIRST ROW
# -----------------------------------------
col1, col2 = st.columns(2)

with col1:
    cgpa = st.number_input(
        "CGPA",
        min_value=0.0,
        max_value=10.0,
        value=8.0,
        step=0.1
    )

with col2:
    tenth = st.number_input(
        "10th Percentage",
        min_value=0.0,
        max_value=100.0,
        value=88.0,
        step=0.1
    )


# -----------------------------------------
# SECOND ROW
# -----------------------------------------
col3, col4 = st.columns(2)

with col3:
    twelfth = st.number_input(
        "12th Percentage",
        min_value=0.0,
        max_value=100.0,
        value=86.0,
        step=0.1
    )

with col4:
    backlogs = st.number_input(
        "Backlogs",
        min_value=0,
        value=0,
        step=1
    )


# -----------------------------------------
# THIRD ROW
# -----------------------------------------
col5, col6 = st.columns(2)

with col5:
    internships = st.number_input(
        "Internships",
        min_value=0,
        value=1,
        step=1
    )

with col6:
    projects = st.number_input(
        "Projects",
        min_value=0,
        value=3,
        step=1
    )


# -----------------------------------------
# FOURTH ROW
# -----------------------------------------
col7, col8 = st.columns(2)

with col7:
    skills = st.number_input(
        "Skills Score",
        min_value=0,
        value=8,
        step=1
    )

with col8:
    aptitude = st.number_input(
        "Aptitude Score",
        min_value=0,
        value=8,
        step=1
    )


# -----------------------------------------
# PREDICTION BUTTON
# -----------------------------------------
st.write("")

if st.button("🔮 Predict Placement"):

    try:

        # Load trained model
        with open("Placement_model.pkl", "rb") as file:
            model = pickle.load(file)

        # Student data
        new_student = [[
            cgpa,
            tenth,
            twelfth,
            backlogs,
            internships,
            projects,
            skills,
            aptitude
        ]]

        # Prediction
        prediction = model.predict(new_student)

        # ---------------------------------
        # RESULT
        # ---------------------------------

        st.markdown(
            '<div class="section-title">📊 Prediction Result</div>',
            unsafe_allow_html=True
        )

        if prediction[0] == 1:

            st.success(
                "🎉 Student is likely to be PLACED!"
            )

        else:

            st.error(
                "❌ Student is likely NOT to be PLACED."
            )

    except FileNotFoundError:

        st.error(
            "❌ Placement_model.pkl file was not found. "
            "Please keep the model file in the same folder as app.py."
        )

    except Exception as e:
        st.error(f"❌ Error: {e}")