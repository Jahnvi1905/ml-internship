# ##This file will be your actual frontend

# import streamlit as st
# import numpy as np
# import pandas as pd
# import pickle

# # st.title("Startup Sucess Predictor App - By Jahnvi")
# st.set_page_config(layout="wide")
# st.markdown("<h1 style='text-align:center;white-space : nowarp;'> The Startup Sucess Predictor App! 🚀 <h1>", unsafe_allow_html=True)

# st.sidebar.header("Startup Parameters")
# experience=st.sidebar.slider("Founder Experience",0,25,5)
# team=st.sidebar.slider("Team Size", 1, 60, 10)
# funding=st.sidebar.slider("Funding Amount (Million $)", 0.1,50.0,5.0)
# market=st.sidebar.slider("Market Size ", 1,10,5)
# innovation = st.sidebar.slider("Innovation Score", 1,10,6)
# marketing = st.sidebar.slider("Marketing Budget", 0.1,20.0,3.0)
# competition = st.sidebar.slider("Competition Level", 1,10,5)
# revenue = st.sidebar.slider("Revenue Growth",-10,100,20)

# industry = 1
# education =1
# stage = 2

# # input_data = np.array([[experience,team,funding,market,innovation,marketing,competition,industry,education,stage,revenue]])
# input_data = pd.DataFrame([{
#     "FounderExperience" : experience,
#     "TeamSize" : team,
#     "FundingAmount" : funding,
#     "MarketSize" : market,
#     "InnovationScore": innovation,
#     "MarketingBudget": marketing,
#     "CompetitionLevel" : competition,
#     "IndustryType": industry,
#     "FounderEducation": education,
#     "ProductStage":stage,
#     "RevenueGrowth":revenue,
# }])

# # print(input_data)
# # print(input_data.shape)
# # print("Founder Experience : ",input_data[0][0])
# # print("Team Size : ",input_data[0][1])
# # print("Funding: ",input_data[0][2])

# log_model = pickle.load(open("Models/logistic_model.pkl","rb"))
# prob_log = log_model.predict_proba(input_data)[0][1]
# # print("Team Size :", input_data["TeamSize"][0])
# # print("Team Size :", input_data.iloc[0,1])
# # print("Probability of success :", prob_log)

# st.subheader("Prediction Result")
# st.metric("Sucess Probability :",f"{prob_log*100 : .2f}")

# if(prob_log>0.5):
#     st.success("Startup is likely to succeed! 🎉")
# else:
#     st.error("Startup is likely to fail.(High Risk) 😞")

## THIS FILE WILL BE OUR ACTUAL FRONTEND

import streamlit as st
import pandas as pd
import pickle
import json

from Tabs.Prediction_tab import show_prediction
from Tabs.Analytics_tab import show_analytics
from Tabs.Downloads_tab import show_downloads

from Auth.auth import signup_user,login_user

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    
st.set_page_config(layout="wide")
st.markdown("<h1 style='text-align:center; white-space:nowrap;'>Startup Success Predictor App </h1>",unsafe_allow_html=True)

def load_models():
    log_model = pickle.load(open("Models/logistic_model.pkl","rb"))
    knn_model = pickle.load(open("Models/knn_model.pkl","rb"))
    rf_model = pickle.load(open("Models/randomForest_model.pkl","rb"))
    return log_model,knn_model,rf_model

log_model,knn_model,rf_model=load_models()

def load_data():
    return pd.read_csv("Data/startup_dataset.csv")
df=load_data()

def load_metrics():
    with open("Models/logistic_metrics.json") as f:
       log_metrics = json.load(f)
    with open("Models/knn_metrics.json") as f:
       knn_metrics = json.load(f)
    with open("Models/rf_metrics.json") as f:
       rf_metrics = json.load(f)
    
    return log_metrics,knn_metrics,rf_metrics
log_metrics,knn_metrics,rf_metrics = load_metrics()

st.sidebar.header("Startup Parameters")

experience = st.sidebar.slider("Founder Experience", 0, 25, 5)
team = st.sidebar.slider("Team Size", 1, 60, 10)
funding = st.sidebar.slider("Funding (Million $)", 0.1, 50.0, 5.0)
market = st.sidebar.slider("Market Size", 1, 10, 5)
innovation = st.sidebar.slider("Innovation Score", 1, 10, 6)
marketing = st.sidebar.slider("Marketing Budget", 0.1, 28.0, 3.0)
competition = st.sidebar.slider("Competition Level", 1, 10, 5)
revenue = st.sidebar.slider("Revenue Growth", -10, 100, 20)

industry = 1
education = 1
stage = 2

input_data = pd.DataFrame([{
    "FounderExperience": experience,
    "TeamSize": team,
    "FundingAmount": funding,
    "MarketSize": market,
    "InnovationScore": innovation,
    "MarketingBudget": marketing,
    "CompetitionLevel": competition,
    "IndustryType": industry,
    "FounderEducation": education,
    "ProductStage": stage,
    "RevenueGrowth": revenue
}])
    
prob_log = log_model.predict_proba(input_data)[0][1]
prob_knn = knn_model.predict_proba(input_data)[0][1]
prob_rf = rf_model.predict_proba(input_data)[0][1]
# LOGIN-SIGNUP STARTS
st.sidebar.title("User Authentication")

menu = ["Login","Signup"]
choice = st.sidebar.selectbox("Select Option",menu)
if not st.session_state.logged_in :
    if choice == "Login":
        username = st.sidebar.text_input("Username")
        password = st.sidebar.text_input("Password",type="password") 
        if st.sidebar.button("Login"):
            if login_user(username,password):
                st.session_state.logged_in = True
                st.success(f"Welcome {username}")
                # st.rerun()
            else:
                st.error("Invalid Credentials")
    elif choice == "Signup":
        new_user = st.sidebar.text_input("New Username")
        new_pass = st.sidebar.text_input("New Password",type="password")
        if st.sidebar.button("Create Account"):
            if signup_user(new_user, new_pass):
                st.success(f"Account created successfully for {new_user}")
            else:
                st.error("Inavalid SignUp or Username already exists")
if st.session_state.logged_in: ## users is logged in
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False

#  LOGIN-SIGNUP ENDS

## LAYOUT
if st.session_state.logged_in :  ## NO-LOGIN
    tab1, tab2, tab3 = st.tabs(["Prediction","Analytics","Downloads"])
    
    with tab1:  
        show_prediction(prob_log, prob_rf=prob_rf, prob_knn=prob_knn, log_model=log_model, input_values=[experience,team,funding,market,innovation,marketing,competition],log_metrics=log_metrics,knn_metrics=knn_metrics,rf_metrics=rf_metrics)
    with tab2:
        show_analytics(df,knn_model,input_data)
    with tab3:
        show_downloads(prob_log, prob_rf, prob_knn, input_data)
else:
    st.warning("Please login to access the dashboard")
