# ⚡ IPL Win Predictor

A lightweight **IPL Match Win Predictor** built using **Python** and **Streamlit**. This project predicts which team has a higher chance of winning a match based on live match parameters such as runs, wickets, overs left, and batting/bowling teams.  

---

## **Project Motivation**

Cricket fans often want to know which team has the upper hand during a match. This project demonstrates a **simple data-driven prediction system** that estimates winning chances using historical IPL match data. It calculates key metrics like **Current Run Rate (CRR)** and **Required Run Rate (RRR)** to make real-time predictions.

---

## **Project Workflow**

1. **Data Exploration & Preparation**
   - Used **two IPL datasets**:
     - **Matches** – Match-level information including teams, venue, winner, etc.  
     - **Deliveries** – Ball-by-ball data including runs scored, wickets, overs, etc.  
   - Cleaned and prepared the data for analysis.

2. **Feature Engineering**
   - Extracted key features from the input form:  
     - Batting Team  
     - Bowling Team  
     - Runs Left  
     - Wickets Left  
     - Overs Left  
   - Calculated:
     - **Current Run Rate (CRR)** = Runs scored per over  
     - **Required Run Rate (RRR)** = Runs needed per remaining over  

3. **Prediction Logic**
   - Compared CRR and RRR with historical match data.  
   - Estimated which team has a **higher probability of winning** at the current stage of the match.

4. **Streamlit Web App**
   - Built a simple and interactive interface.  
   - Users input match parameters and get a **prediction of the likely winner** instantly.

---

## **Repository Structure**
```
ipl-win-predictor/
│
├─ dataset/                                          # IPL matches and deliveries CSV files
├─ notebooks/                                        # Jupyter notebooks for EDA and modeling
├─ model/                                            # Trained pipeline
├─ app.py                                            # Streamlit application
├─ requirements.txt                                  # Python dependencies
├─ screenshots/                                      # Screenshots of the app
├─ README.md                                         # Project documentation
└─ .gitignore                                        # Files/folders to ignore in Git

```


---

## **Web Application Screenshots**

### **Home Page**
![Home Page](screenshots/home.png)

### **Prediction Form**
![Input Form](screenshots/form.png)

### **Predicted Winner**
![Predicted Winner](screenshots/predict.png)

---

## **Notebooks & Code**

### **Notebooks**
- [Notebook](notebooks/ipl.ipynb) 


### **Source Code**
- [Flask App](app.py)  


---

## **Installation & Usage**

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ipl-win-predictor.git
cd ipl-win-predictor
