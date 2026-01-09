import streamlit as st
import pickle
import pandas as pd
import os

# list of teams in ipl
teams =['Sunrisers Hyderabad','Royal Challengers Bangalore','Mumbai Indians','Kolkata Knight Riders','Kings XI Punjab','Chennai Super Kings','Rajasthan Royals','Delhi Capitals']
# list of city from the dataset
city = ['Hyderabad', 'Bangalore', 'Mumbai', 'Indore', 'Kolkata', 'Delhi',
       'Chandigarh', 'Jaipur', 'Chennai', 'Cape Town', 'Port Elizabeth',
       'Durban', 'Centurion', 'East London', 'Johannesburg', 'Kimberley',
       'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
       'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
       'Sharjah', 'Mohali', 'Bengaluru']

# loading our trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__),'model')
with open(os.path.join(MODEL_PATH,'pipe.pkl'),'rb') as f :
    pipe = pickle.load(f)


# our result function (also derived fields)
def result():
    '''We will be using the information submitted by the user and calculate our derived features. after that we will find the probablities'''
    runs_left = target - score
    balls_left = 120 -(overs *6)
    wickets_left = 10-wicket
    crr = score/overs
    rrr = (runs_left*6)/balls_left
    
    input_df = pd.DataFrame({'batting_team': [batting_team],'bowling_team':[bowling_team],'city':[select_city],
                             'runs_left':[runs_left],'balls_left':[balls_left],'wickets_left':[wickets_left],
                             'total_runs_x':[target],'crr':[crr],'rrr':[rrr]
                             })
    
    result = pipe.predict_proba(input_df)
    loss = result[0][0]
    win= result [0][1]
    st.subheader(batting_team + ' -  ' + str(round(win*100,1)) +'%')
    st.subheader(bowling_team + ' -  ' + str(round(loss*100,1)) +'%')
    


# ui
st.title('Who will WIN the IPL Match?')
st.subheader("Let's predict!") 

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div>The Batting Team</div>', unsafe_allow_html=True)
    batting_team = st.selectbox('',teams)
with col2:
    st.markdown('<div>The Bowling Team</div>', unsafe_allow_html=True)
    bowling_team = st.selectbox('',[ team for team in teams if team != batting_team])

st.markdown('<div>City</div>', unsafe_allow_html=True)    
select_city = st.selectbox('',sorted(city))

st.markdown('<div>Target Score</div>', unsafe_allow_html=True)
target = st.number_input('',min_value=0,max_value=500,step=1)

col3,col4,col5 = st.columns(3)
with col3 :
    st.markdown('<div>Current Score</div>', unsafe_allow_html=True)
    score = st.number_input(' ',min_value=0,max_value=500,step=1)
with col4:
    st.markdown('<div>Over</div>', unsafe_allow_html=True)
    overs = st.number_input(' ',min_value=0, max_value=20)
with col5:
    st.markdown('<div>Wickets</div>', unsafe_allow_html=True)
    wicket = st.number_input(' ',min_value=0,max_value=10,step=1)
    
if st.button('Predict Probability'):
    required_fields_valid = all([
        batting_team != bowling_team,
        score >=0,
        overs > 0,
        wicket >=0
    ])
    
    if not required_fields_valid : 
        st.error('Please fill all the fields correctly')
        
    else :
        result()
        
        
        
        
        
st.markdown("""
    <style>
    .stApp {
        background-color: #1b1b1b;  /* pure black */
        color: #ffffff;             /* text color */
    }
    .stColumns {
        gap: 30px;  
    }       
    div.stButton > button {
        background-color: #FFD700;  /* yellow color */
        color: #000000;             /* black text */
        font-weight: bolder;
        border-radius: 12px;
        padding: 10px 0;
        font-size: 18px;
        width: 181px;
    }
    div.stButton > button:hover {
        background-color: #FFC300;  /* darker yellow on hover */
        border: 2px solid #FFC300;
        cursor: pointer;
    }
    </style>
""", unsafe_allow_html=True)