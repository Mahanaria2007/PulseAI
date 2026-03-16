# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.ensemble import RandomForestClassifier

# # -------- PAGE CONFIG --------

# st.set_page_config(
#     page_title="PulseAI",
#     page_icon="🧬",
#     layout="centered"
# )

# # -------- DARK STYLE --------

# st.markdown("""
# <style>

# .stApp {
#     background-color: #0b0f1a;
# }

# h1, h2, h3, h4 {
#     text-align: center;
# }

# </style>
# """, unsafe_allow_html=True)

# # -------- LOGO --------

# st.image("pulseai.png", width=250)

# # -------- TITLE --------

# st.title("PulseAI Diabetes Analyzer")
# st.write("AI-powered diabetes risk estimation from blood values.")

# # -------- DATASET --------

# data = pd.read_csv(
# "https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv"
# )

# X = data[["Glucose","BMI"]]
# y = data["Outcome"]

# # -------- MODEL --------

# model = RandomForestClassifier()
# model.fit(X,y)

# # -------- INPUT --------

# st.subheader("Enter Blood Values")

# col1, col2 = st.columns(2)

# with col1:
#     glucose = st.number_input("Glucose (mg/dL)", min_value=0.0)

# with col2:
#     bmi = st.number_input("BMI", min_value=0.0)

# # -------- ANALYZE --------

# if st.button("Analyze"):

#     if glucose == 0 or bmi == 0:
#         st.warning("Please enter valid values.")
#     else:

#         input_data = [[glucose,bmi]]

#         prediction = model.predict(input_data)
#         probability = model.predict_proba(input_data)

#         confidence = max(probability[0]) * 100

#         st.subheader("AI Result")

#         if prediction[0] == 1:
#             st.error("High Diabetes Risk")
#         else:
#             st.success("Low Diabetes Risk")

#         st.write("AI Confidence:", round(confidence,2), "%")

#         # chart

#         labels = ["Glucose","BMI"]
#         values = [glucose,bmi]

#         fig, ax = plt.subplots()
#         ax.bar(labels, values)

#         st.pyplot(fig)





# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.ensemble import RandomForestClassifier
# import base64

# # -------- PAGE CONFIG --------

# st.set_page_config(
#     page_title="PulseAI",
#     page_icon="🧬",
#     layout="centered"
# )

# # -------- BACKGROUND --------

# def set_background():
#     with open("pulseAI.png", "rb") as file:
#         encoded = base64.b64encode(file.read()).decode()

#     st.markdown(
#         f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/png;base64,{encoded}");
#             background-size: cover;
#             background-position: center;
#             background-repeat: no-repeat;
#         }}
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

# set_background()

# # -------- TITLE --------

# st.title("🧬 PulseAI Diabetes Analyzer")
# st.write("Enter your health values and let the AI estimate diabetes risk.")

# # -------- LOAD DATA --------

# data = pd.read_csv(
# "https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv"
# )

# X = data[["Glucose","BMI"]]
# y = data["Outcome"]

# # -------- TRAIN MODEL --------

# model = RandomForestClassifier()
# model.fit(X,y)

# # -------- USER INPUT --------

# st.subheader("Enter Blood Values")

# col1, col2 = st.columns(2)

# with col1:
#     glucose = st.number_input("Glucose Level (mg/dL)", min_value=0.0)

# with col2:
#     bmi = st.number_input("BMI", min_value=0.0)

# # -------- ANALYZE --------

# if st.button("Analyze"):

#     if glucose == 0 or bmi == 0:
#         st.warning("Please enter valid values.")
#     else:

#         input_data = [[glucose,bmi]]

#         prediction = model.predict(input_data)
#         probability = model.predict_proba(input_data)

#         confidence = max(probability[0]) * 100

#         st.subheader("AI Result")

#         if prediction[0] == 1:
#             st.error("High Diabetes Risk")
#         else:
#             st.success("Low Diabetes Risk")

#         st.write("AI Confidence:", round(confidence,2), "%")

#         # -------- CHART --------

#         st.subheader("Blood Value Chart")

#         labels = ["Glucose","BMI"]
#         values = [glucose,bmi]

#         fig, ax = plt.subplots()
#         ax.bar(labels, values)

#         ax.set_ylabel("Value")
#         ax.set_title("Your Blood Test Values")

#         st.pyplot(fig)





# import streamlit as st
# import pandas as pd
# from sklearn.ensemble import RandomForestClassifier
# import plotly.graph_objects as go
# import base64

# # -------- PAGE CONFIG --------

# st.set_page_config(
#     page_title="PulseAI",
#     page_icon="🧬",
#     layout="centered"
# )

# # -------- BACKGROUND --------

# def set_background():
#     with open("pulseAI.png", "rb") as file:
#         encoded = base64.b64encode(file.read()).decode()

#     st.markdown(
#         f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/png;base64,{encoded}");
#             background-size: cover;
#             background-position: center;
#             background-repeat: no-repeat;
#         }}
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

# set_background()

# # -------- TITLE --------

# st.title("🧬 PulseAI Diabetes Analyzer")
# st.write("Enter your health values and let the AI estimate diabetes risk.")

# # -------- LOAD DATA --------

# data = pd.read_csv(
# "https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv"
# )

# X = data[["Glucose","BMI"]]
# y = data["Outcome"]

# # -------- TRAIN MODEL --------

# model = RandomForestClassifier()
# model.fit(X,y)

# # -------- USER INPUT --------

# st.subheader("Enter Blood Values")

# col1, col2 = st.columns(2)

# with col1:
#     glucose = st.number_input("Glucose Level (mg/dL)", min_value=0.0)

# with col2:
#     bmi = st.number_input("BMI", min_value=0.0)

# # -------- ANALYZE --------

# if st.button("Analyze"):

#     if glucose == 0 or bmi == 0:
#         st.warning("Please enter valid values.")
#     else:

#         input_data = [[glucose,bmi]]

#         prediction = model.predict(input_data)
#         probability = model.predict_proba(input_data)

#         confidence = max(probability[0]) * 100

#         st.subheader("AI Result")

#         if prediction[0] == 1:
#             st.error("High Diabetes Risk")
#         else:
#             st.success("Low Diabetes Risk")

#         st.write("AI Confidence:", round(confidence,2), "%")

#         # -------- PROFESSIONAL CHART --------

#         st.subheader("Blood Value Visualization")

#         fig = go.Figure()

#         fig.add_trace(go.Bar(
#             x=["Glucose"],
#             y=[glucose],
#             name="Glucose",
#             marker_color="#00C2FF"
#         ))

#         fig.add_trace(go.Bar(
#             x=["BMI"],
#             y=[bmi],
#             name="BMI",
#             marker_color="#8A2BE2"
#         ))

#         fig.update_layout(
#             title="Patient Blood Values",
#             template="plotly_dark",
#             height=400
#         )

#         st.plotly_chart(fig, use_container_width=True)






# import streamlit as st
# import pandas as pd
# from sklearn.ensemble import RandomForestClassifier
# import plotly.graph_objects as go
# import base64

# # -------- PAGE CONFIG --------

# st.set_page_config(
#     page_title="PulseAI",
#     page_icon="🧬",
#     layout="centered"
# )

# # -------- BACKGROUND --------

# def set_background():
#     with open("pulseAI.png", "rb") as file:
#         encoded = base64.b64encode(file.read()).decode()

#     st.markdown(
#         f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/png;base64,{encoded}");
#             background-size: cover;
#             background-position: center;
#             background-repeat: no-repeat;
#         }}
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

# set_background()

# # -------- TITLE --------

# st.title("🧬 PulseAI Diabetes Analyzer")
# st.write("Enter your health values and let the AI estimate diabetes risk.")

# # -------- DATASET --------

# data = pd.read_csv(
# "https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv"
# )

# X = data[["Glucose","BMI"]]
# y = data["Outcome"]

# # -------- MODEL --------

# model = RandomForestClassifier()
# model.fit(X,y)

# # -------- INPUT --------

# st.subheader("Enter Blood Values")

# col1, col2 = st.columns(2)

# with col1:
#     glucose = st.number_input("Glucose Level (mg/dL)", min_value=0.0)

# with col2:
#     bmi = st.number_input("BMI", min_value=0.0)

# # -------- ANALYZE --------

# if st.button("Analyze"):

#     if glucose == 0 or bmi == 0:
#         st.warning("Please enter valid values.")
#     else:

#         input_data = [[glucose,bmi]]

#         prediction = model.predict(input_data)
#         probability = model.predict_proba(input_data)

#         confidence = max(probability[0]) * 100

#         # -------- RISK SCORE --------

#         risk_score = 0

#         if glucose >= 126:
#             risk_score += 2
#         elif glucose >= 100:
#             risk_score += 1

#         if bmi >= 30:
#             risk_score += 2
#         elif bmi >= 25:
#             risk_score += 1

#         risk_rate = risk_score * 25

#         # -------- AI RESULT --------

#         st.subheader("AI Result")

#         if prediction[0] == 1:
#             st.error("High Diabetes Risk")
#         else:
#             st.success("Low Diabetes Risk")

#         st.write("AI Confidence:", round(confidence,2), "%")

#         # -------- PROFESSIONAL CHART --------

#         st.subheader("PulseAI Risk Analysis")

#         labels = ["Glucose","BMI"]
#         values = [glucose,bmi]

#         fig = go.Figure()

#         # bars
#         fig.add_trace(go.Bar(
#             x=labels,
#             y=values,
#             name="Health Values",
#             marker_color="#00C2FF"
#         ))

#         # risk line
#         fig.add_trace(go.Scatter(
#             x=labels,
#             y=[risk_rate, risk_rate],
#             mode="lines+markers",
#             name="Risk Level",
#             line=dict(color="red", width=3)
#         ))

#         # confidence line
#         fig.add_trace(go.Scatter(
#             x=labels,
#             y=[confidence, confidence],
#             mode="lines+markers",
#             name="AI Confidence",
#             line=dict(color="purple", width=3)
#         ))

#         fig.update_layout(
#             title="Patient Risk Dashboard",
#             template="plotly_dark",
#             height=450
#         )

#         st.plotly_chart(fig, use_container_width=True)




# import streamlit as st
# import pandas as pd
# from sklearn.ensemble import RandomForestClassifier
# import plotly.graph_objects as go
# import base64

# # -------- PAGE CONFIG --------

# st.set_page_config(
#     page_title="PulseAI",
#     page_icon="🧬",
#     layout="centered"
# )

# # -------- BACKGROUND --------

# def set_background():
#     with open("pulseAI.png", "rb") as file:
#         encoded = base64.b64encode(file.read()).decode()

#     st.markdown(
#         f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/png;base64,{encoded}");
#             background-size: cover;
#             background-position: center;
#             background-repeat: no-repeat;
#         }}
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

# set_background()

# # -------- TITLE --------

# st.title("🧬 PulseAI Diabetes Analyzer")
# st.write("Enter your health values and let the AI estimate diabetes risk.")

# # -------- LOAD DATA --------

# data = pd.read_csv(
# "https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv"
# )

# X = data[["Glucose","BMI"]]
# y = data["Outcome"]

# # -------- TRAIN MODEL --------

# model = RandomForestClassifier()
# model.fit(X,y)

# # -------- USER INPUT --------

# st.subheader("Enter Blood Values")

# col1, col2 = st.columns(2)

# with col1:
#     glucose = st.number_input("Glucose Level (mg/dL)", min_value=0.0)

# with col2:
#     bmi = st.number_input("BMI", min_value=0.0)

# # -------- ANALYZE --------

# if st.button("Analyze"):

#     if glucose == 0 or bmi == 0:
#         st.warning("Please enter valid values.")
#     else:

#         input_data = [[glucose,bmi]]

#         prediction = model.predict(input_data)
#         probability = model.predict_proba(input_data)

#         confidence = max(probability[0]) * 100

#         # -------- RISK SCORE --------

#         risk_score = 0

#         if glucose >= 126:
#             risk_score += 2
#         elif glucose >= 100:
#             risk_score += 1

#         if bmi >= 30:
#             risk_score += 2
#         elif bmi >= 25:
#             risk_score += 1

#         risk_rate = risk_score * 25

#         # -------- AI RESULT --------

#         st.subheader("AI Result")

#         if prediction[0] == 1:
#             st.error("High Diabetes Risk")
#         else:
#             st.success("Low Diabetes Risk")

#         st.write("AI Confidence:", round(confidence,2), "%")

#         # -------- RISK GAUGE --------

#         st.subheader("Diabetes Risk Meter")

#         fig = go.Figure(go.Indicator(
#             mode="gauge+number",
#             value=risk_rate,
#             title={'text': "Risk Level"},
#             gauge={
#                 'axis': {'range': [0,100]},
#                 'bar': {'color': "red"},
#                 'steps': [
#                     {'range': [0,25], 'color': "#00ff99"},
#                     {'range': [25,50], 'color': "#ffff66"},
#                     {'range': [50,75], 'color': "#ff9933"},
#                     {'range': [75,100], 'color': "#ff3333"}
#                 ]
#             }
#         ))

#         st.plotly_chart(fig, use_container_width=True)

#         # -------- BLOOD VALUE CHART --------

#         st.subheader("Blood Values")

#         fig2 = go.Figure()

#         fig2.add_trace(go.Bar(
#             x=["Glucose","BMI"],
#             y=[glucose,bmi],
#             marker_color=["#00C2FF","#8A2BE2"]
#         ))

#         fig2.update_layout(
#             title="Patient Health Values",
#             template="plotly_dark",
#             height=400
#         )

#         st.plotly_chart(fig2, use_container_width=True)



import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import plotly.graph_objects as go
import base64
import io
from reportlab.pdfgen import canvas

# -------- PAGE CONFIG --------

st.set_page_config(
    page_title="PulseAI",
    page_icon="🧬",
    layout="centered"
)

# -------- BACKGROUND --------

def set_background():
    with open("pulseAI.png", "rb") as file:
        encoded = base64.b64encode(file.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_background()

# -------- TITLE --------

st.title("🧬 PulseAI Diabetes Analyzer")
st.write("Enter your health values and let the AI estimate diabetes risk.")

# -------- LOAD DATA --------

data = pd.read_csv(
"https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv"
)

X = data[["Glucose","BMI"]]
y = data["Outcome"]

# -------- TRAIN MODEL --------

model = RandomForestClassifier()
model.fit(X,y)

# -------- USER INPUT --------

st.subheader("Enter Blood Values")

col1, col2 = st.columns(2)

with col1:
    glucose = st.number_input("Glucose Level (mg/dL)", min_value=0.0)

with col2:
    bmi = st.number_input("BMI", min_value=0.0)

# -------- ANALYZE --------

if st.button("Analyze"):

    if glucose == 0 or bmi == 0:
        st.warning("Please enter valid values.")
    else:

        input_data = [[glucose,bmi]]

        prediction = model.predict(input_data)
        probability = model.predict_proba(input_data)

        confidence = max(probability[0]) * 100

        # -------- RISK SCORE --------

        risk_score = 0

        if glucose >= 126:
            risk_score += 2
        elif glucose >= 100:
            risk_score += 1

        if bmi >= 30:
            risk_score += 2
        elif bmi >= 25:
            risk_score += 1

        risk_rate = risk_score * 25

        # -------- AI RESULT --------

        st.subheader("AI Result")

        if prediction[0] == 1:
            st.error("High Diabetes Risk")
        else:
            st.success("Low Diabetes Risk")

        st.write("AI Confidence:", round(confidence,2), "%")

        # -------- RISK GAUGE --------

        st.subheader("Diabetes Risk Meter")

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_rate,
            title={'text': "Risk Level"},
            gauge={
                'axis': {'range': [0,100]},
                'bar': {'color': "red"},
                'steps': [
                    {'range': [0,25], 'color': "#00ff99"},
                    {'range': [25,50], 'color': "#ffff66"},
                    {'range': [50,75], 'color': "#ff9933"},
                    {'range': [75,100], 'color': "#ff3333"}
                ]
            }
        ))

        st.plotly_chart(fig, use_container_width=True)

        # -------- BLOOD VALUE CHART --------

        st.subheader("Blood Values")

        fig2 = go.Figure()

        fig2.add_trace(go.Bar(
            x=["Glucose","BMI"],
            y=[glucose,bmi],
            marker_color=["#00C2FF","#8A2BE2"]
        ))

        fig2.update_layout(
            title="Patient Health Values",
            template="plotly_dark",
            height=400
        )

        st.plotly_chart(fig2, use_container_width=True)

        # -------- HEALTH SUGGESTIONS --------

        st.subheader("AI Health Suggestions")

        if risk_rate <= 25:
            st.success("Your risk level is low.")
            st.write("- Maintain a balanced diet.")
            st.write("- Exercise regularly.")
            st.write("- Continue routine health checkups.")

        elif risk_rate <= 50:
            st.warning("Moderate diabetes risk detected.")
            st.write("- Reduce sugar intake.")
            st.write("- Increase physical activity.")
            st.write("- Monitor glucose occasionally.")

        elif risk_rate <= 75:
            st.warning("Elevated diabetes risk.")
            st.write("- Improve diet habits.")
            st.write("- Exercise more frequently.")
            st.write("- Consider a medical checkup.")

        else:
            st.error("High diabetes risk.")
            st.write("- Consult a healthcare professional.")
            st.write("- Monitor glucose levels regularly.")
            st.write("- Seek medical advice.")

        # -------- PDF REPORT --------

        buffer = io.BytesIO()

        c = canvas.Canvas(buffer)

        c.drawString(100,750,"PulseAI Medical Report")
        c.drawString(100,720,f"Glucose: {glucose}")
        c.drawString(100,700,f"BMI: {bmi}")
        c.drawString(100,680,f"Risk Score: {risk_rate}")
        c.drawString(100,660,f"AI Confidence: {round(confidence,2)}%")

        c.save()

        pdf = buffer.getvalue()

        st.download_button(
            "Download Medical Report",
            pdf,
            "pulseai_report.pdf"
        )

# -------- REFERENCE INFO --------

st.subheader("Reference Information")

st.info("Normal fasting glucose: below 100 mg/dL")
st.info("Prediabetes fasting glucose: 100–125 mg/dL")
st.info("Diabetes fasting glucose: 126 mg/dL or higher")

st.info("Normal BMI: 18.5–24.9")
st.info("Overweight BMI: 25–29.9")
st.info("Obese BMI: 30 or higher")

# -------- DISCLAIMER --------

st.warning(
"This tool is for educational purposes only and does not replace professional medical advice."
)