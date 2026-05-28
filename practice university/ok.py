import matplotlib.pyplot as plt
import pandas as pd
import joblib
import streamlit as st

data= pd.read_csv('data.csv')
model= joblib.load('logr_model.pkl')

# st.subheader("Churn by Gender")
# gender_churn = data.groupby("gender")["Churn"].value_counts().unstack()
# st.dataframe(gender_churn)


# # Plotting the stacked bar chart
# fig, ax = plt.subplots(figsize=(6, 5))
# colors = ['#003f5c', 'skyblue']  # Dark blue and medium/light blue
# gender_churn.plot(kind='bar', stacked=True, color=colors, ax=ax)
# plt.grid(axis= 'y', linestyle= '-', alpha= 0.7, color= "#969595")

# st.subheader("Input Features For Sample Prediction")

# feature_names = [
#     'gender', 'SeniorCitizen', 'Partner', 'Dependents', 'tenure', 'PhoneService', 'MultipleLines',
#     'InternetService', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport',
#     'StreamingTV', 'Contract', 'PaperlessBilling', 'PaymentMethod', 'MonthlyCharges', 'TotalCharges'    
# ]


# default_values= [{
#             'gender': 'Male',
#             'SeniorCitizen': 'Yes',
#             'Partner': 'Yes',
#             'Dependents': 'No',
#             'tenure': 12,
#             'PhoneService': 'No',
#             'MultipleLines': 'No',
#             'InternetService': 'Fiber optic',
#             'OnlineSecurity': 'No',
#             'OnlineBackup': 'Yes',
#             'DeviceProtection': 'No',
#             'TechSupport': 'No',
#             'StreamingTV': 'Yes',
#             'Contract': 'Month-to-month',
#             'PaperlessBilling': 'Yes',
#             'PaymentMethod': 'Electronic check',
#             'MonthlyCharges': 50.0,
#             'TotalCharges': 150
#             }]

# input_df= pd.DataFrame(default_values)

# # Define column configurations
# column_config = {
#     "gender": st.column_config.SelectboxColumn("Gender", options=["Male", "Female"]),
#     "SeniorCitizen": st.column_config.SelectboxColumn("Senior Citizen", options=["Yes", "No"]),
#     "Partner": st.column_config.SelectboxColumn("Partner", options=["Yes", "No"]),
#     "Dependents": st.column_config.SelectboxColumn("Dependents", options=["Yes", "No"]),
#     "Tenure": st.column_config.NumberColumn("Tenure (in months)", min_value=0, max_value=100, step=1),
#     "PhoneService": st.column_config.SelectboxColumn("Phone Service", options=["Yes", "No"]),
#     "MultipleLines": st.column_config.SelectboxColumn("Multiple Lines", options=["Yes", "No", "No phone service"]),
#     "InternetService": st.column_config.SelectboxColumn("Internet Service", options=["DSL", "Fiber optic", "No"]),
#     "OnlineSecurity": st.column_config.SelectboxColumn("Online Security", options=["Yes", "No", "No internet service"]),
#     "OnlineBackup": st.column_config.SelectboxColumn("Online Backup", options=["Yes", "No", "No internet service"]),
#     "DeviceProtection": st.column_config.SelectboxColumn("Device Protection", options=["Yes", "No", "No internet service"]),
#     "TechSupport": st.column_config.SelectboxColumn("Tech Support", options=["Yes", "No", "No internet service"]),
#     "StreamingTV": st.column_config.SelectboxColumn("Streaming TV", options=["Yes", "No", "No internet service"]),
#     "Contract": st.column_config.SelectboxColumn("Contract", options=["Month-to-month", "One year", "Two year"]),
#     "PaperlessBilling": st.column_config.SelectboxColumn("Paperless Billing", options=["Yes", "No"]),
#     "PaymentMethod": st.column_config.SelectboxColumn("Payment Method", options=[
#         "Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"
#     ]),
#     "MonthlyCharges": st.column_config.NumberColumn("Monthly Charges", min_value=0.0, max_value=200.0, step=1.0),
#     "TotalCharge": st.column_config.NumberColumn("TotalCharge", min_value=0, max_value=10000.0, step=10.0)  
# }

# # Show data editor with dropdowns
# edited_df = st.data_editor(
#     input_df,
#     column_config= column_config,
#     num_rows= "fixed",
#     use_container_width= True
# )

# # Backend mappings
# mappings = {
#     'gender': {'Male': 1, 'Female': 0},
#     'SeniorCitizen': {'Yes': 1, 'No': 0},
#     'Partner': {'Yes': 1, 'No': 0},
#     'Dependents': {'Yes': 1, 'No': 0},
#     'PhoneService': {'Yes': 1, 'No': 0},
#     'MultipleLines': {'Yes': 1, 'No': 0, 'No phone service': 2},
#     'InternetService': {'DSL': 0, 'Fiber optic': 1, 'No': 2},
#     'OnlineSecurity': {'Yes': 1, 'No': 0, 'No internet service': 2},
#     'OnlineBackup': {'Yes': 1, 'No': 0, 'No internet service': 2},
#     'DeviceProtection': {'Yes': 1, 'No': 0, 'No internet service': 2},
#     'TechSupport': {'Yes': 1, 'No': 0, 'No internet service': 2},
#     'StreamingTV': {'Yes': 1, 'No': 0, 'No internet service': 2},
#     'Contract': {'Month-to-month': 0, 'One year': 1, 'Two year': 2},
#     'PaperlessBilling': {'Yes': 1, 'No': 0},
#     'PaymentMethod': {'Electronic check': 0, 'Mailed check': 1,
#     'Bank transfer (automatic)': 2, 'Credit card (automatic)': 3}
# }

# # Preprocessing before prediction
# def preprocess_input(row):
#     processed = []
#     for col in feature_names:
#         val = row[col]
#         if col in mappings:
#             mapped_val = mappings[col].get(val, 0)
#             processed.append(mapped_val)
#         else:
#             processed.append(val)
#     return processed

# # Prediction
# if st.button("Predict"):
#     try:
#         input_row = edited_df.iloc[0]

#         # Manual validation
#         if input_row["tenure"] > 100:
#             st.warning("Tenure should not exceed 100 months.")
#         elif input_row["MonthlyCharges"] > 200:
#             st.warning("Monthly Charges should not exceed 200.")
#         elif input_row["TotalCharges"] > 10000:
#             st.warning("Total Charges should not exceed 10,000.")
#         else:
#             processed_input = preprocess_input(input_row)
#             prediction = model.predict([processed_input])[0]
#             st.success(f"Prediction: {'Churn' if prediction == 1 else 'No Churn'}")
#     except Exception as e:
#         st.error(f"Error during prediction: {e}")
 

df = pd.DataFrame({"Name": ["Alice", "Bob"], "Age": [25, 30]})

edited_df = st.data_editor(df, use_container_width=True)

if not df.equals(edited_df):
    st.write("✅ You made changes:")
    st.dataframe(edited_df)
else:
    st.info("No changes made.")

#     # --- Define the Queries for the Dropdown ---
# analysis_queries = [
#     "Select a Query...", # Placeholder default
#     "What is the overall churn rate?",
#     "What is the churn rate by Contract Type?",
#     "What is the average MonthlyCharges for churned vs. non-churned customers?",
#     "Identify customers with 'Fiber optic' internet service who have churned.",
#     "Show top 5 Payment Methods by Churn Count."
# ]

# st.header("Select a Query to Get Insights:")

# # Create the dropdown menu with the queries
# selected_query = st.selectbox(
#     "Choose a question to analyze:",
#     analysis_queries
# )

# st.markdown("---")
# st.subheader("Query Result:")

# # --- 3. Execute Python Code based on Selected Query ---
# if selected_query == "Select a Query...":
#     st.info("Please select a query from the dropdown above to see the analysis.")

# elif selected_query == "What is the overall churn rate?":
#     st.write("### Overall Churn Rate")
#     overall_churn_rate = df['Churn_Numeric'].mean() * 100
#     st.write(f"The overall churn rate across all customers is: *{overall_churn_rate:.2f}%*")
#     st.markdown("---")

# elif selected_query == "What is the churn rate by Contract Type?":
#     st.write("### Churn Rate by Contract Type")
#     churn_by_contract = df.groupby('Contract')['Churn_Numeric'].mean().sort_values(ascending=False) * 100
#     st.write("Churn Rate by Contract Type (%):")
#     st.dataframe(churn_by_contract.to_frame(name='Churn Rate (%)')) # Display as DataFrame
#     st.markdown("---")

# elif selected_query == "What is the average MonthlyCharges for churned vs. non-churned customers?":
#     st.write("### Average Monthly Charges by Churn Status")
#     avg_monthly_charges_by_churn = df.groupby('Churn')['MonthlyCharges'].mean()
#     st.write("Average Monthly Charges:")
#     st.dataframe(avg_monthly_charges_by_churn.to_frame(name='Average Monthly Charges'))
#     st.markdown("---")

# elif selected_query == "Identify customers with 'Fiber optic' internet service who have churned.":
#     st.write("### Fiber Optic Internet Customers Who Churned")
#     fiber_optic_churners = df[(df['InternetService'] == 'Fiber optic') & (df['Churn'] == 'Yes')]
#     if not fiber_optic_churners.empty:
#         st.write("Here are the customer IDs and their relevant details:")
#         st.dataframe(fiber_optic_churners[['customerID', 'MonthlyCharges', 'tenure', 'PaymentMethod']])
#     else:
#         st.write("No customers with 'Fiber optic' internet service have churned in this dataset.")
#     st.markdown("---")

# elif selected_query == "Show top 5 Payment Methods by Churn Count.":
#     st.write("### Top 5 Payment Methods by Churn Count")
#     churned_customers = df[df['Churn'] == 'Yes']
#     if not churned_customers.empty:
#         top_payment_methods = churned_customers['PaymentMethod'].value_counts().head(5)
#         st.write("Payment methods most frequently used by churned customers:")
#         st.dataframe(top_payment_methods.to_frame(name='Churn Count'))
#     else:
#         st.write("No churned customers found in the dataset to analyze payment methods.")
#     st.markdown("---")

# Query Dropdown Section
    st.subheader("📊 Frequently Asked Questions (EDA Insights)")

    analysis_queries = [
        "Select a Query...",  # Placeholder
        "What is the overall churn rate?",
        "Which contract type has the highest churn rate?",
        "Are customers with Paperless Billing more likely to churn?",
        "Does tenure affect customer churn?",
        "Do senior citizens churn more than others?",
        "What is the relationship between Internet service and churn?"
    ]

    selected_query = st.selectbox("Choose a question to analyze:", analysis_queries)
    st.markdown("---")
    st.subheader("Query Result:")

    if selected_query == "Select a Query...":
        st.info("Please select a query from the dropdown above to see the analysis.")

    elif selected_query == "What is the overall churn rate?":
        churn_rate = data['Churn'].value_counts(normalize=True).mul(100).round(2)
        st.write(f"✅ **Churned**: {churn_rate['Yes']}%")
        st.write(f"✅ **Not Churned**: {churn_rate['No']}%")
        st.markdown("The overall churn rate indicates how many customers have left the service.")
        st.markdown("---")

    elif selected_query == "Which contract type has the highest churn rate?":
        contract_churn = data.groupby("Contract")["Churn"].value_counts(normalize=True).unstack().round(2)
        max_churn_type = contract_churn['Yes'].idxmax()
        churn_value = contract_churn['Yes'].max() * 100
        st.write(f"📄 **Contract Type with Highest Churn**: {max_churn_type}")
        st.write(f"🔢 **Churn Rate**: {churn_value:.2f}%")
        st.markdown("Customers with a month-to-month contract tend to churn more often.")
        st.markdown("---")

    elif selected_query == "Are customers with Paperless Billing more likely to churn?":
        billing_churn = data.groupby("PaperlessBilling")["Churn"].value_counts(normalize=True).unstack()
        rate = billing_churn.loc["Yes", "Yes"] * 100
        st.write(f"📄 **Paperless Billing Churn Rate**: {rate:.2f}%")
        st.markdown("Customers using paperless billing may be more likely to churn.")
        st.markdown("---")

    elif selected_query == "Does tenure affect customer churn?":
        st.markdown("""
        - Customers with **shorter tenure** are more likely to churn.
        - Long-tenure customers tend to be more loyal and stable.
        - This relationship can be visualized using a histogram or boxplot of tenure vs. churn.
        """)
        st.markdown("---")

    elif selected_query == "Do senior citizens churn more than others?":
        senior_churn = data.groupby("SeniorCitizen")["Churn"].value_counts(normalize=True).unstack()
        rate_senior = senior_churn.loc[1, "Yes"] * 100
        rate_non_senior = senior_churn.loc[0, "Yes"] * 100
        st.write(f"🧓 **Senior Citizens Churn Rate**: {rate_senior:.2f}%")
        st.write(f"🧍 **Non-Senior Citizens Churn Rate**: {rate_non_senior:.2f}%")
        st.markdown("Senior citizens have a slightly higher churn rate, possibly due to service expectations or affordability.")
        st.markdown("---")

    elif selected_query == "What is the relationship between Internet service and churn?":
        internet_churn = data.groupby("InternetService")["Churn"].value_counts(normalize=True).unstack().round(2)
        st.dataframe(internet_churn[['Yes']].rename(columns={"Yes": "Churn Rate"}))
        st.markdown("""
        - **Fiber optic** users show the highest churn rates.
        - Customers with **No internet service** churn the least, likely due to minimal service use.
        """)
        st.markdown("---")
