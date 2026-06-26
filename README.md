# Heart Disease Risk Prediction Project
This project demonstrates a complete machine learning workflow:
1. Identify data problems
2. Handle missing values
3. Handle class imbalance
4. Train multiple models
5. Select and save the best model
6. Deploy using Streamlit

## Dataset Problems
The original dataset contains:
- Missing values
- Mixed numerical and categorical columns
- Class imbalance in the target variable
- A highly missing column: Alcohol Consumption

## Final Model
The final model uses selected health-related numerical features and predicts:
- 0 = No heart disease risk
- 1 = Heart disease risk

## Run the App
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Files
```text
model/heart_disease_risk_model.pkl
model/features.json
model/model_scores.json
app.py
requirements.txt
README.md
```