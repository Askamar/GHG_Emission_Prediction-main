import streamlit as st
import joblib
import numpy as np
import pandas as pd
from utils import visualizer, style
from utils.preprocessor import preprocess_input

# Apply custom styling
# Force CSS Reload
style.apply_custom_css_v2()

# Load model and scaler
model = joblib.load('models/LR_model.pkl')

scaler = joblib.load('models/scaler.pkl')

st.title("Supply Chain Emissions Prediction")

st.markdown("""
This app predicts **Supply Chain Emission Factors with Margins** based on DQ metrics and other parameters.
""")

# Create tabs
tab1, tab2 = st.tabs(["Single Prediction", "Bulk Prediction"])

with tab1:
    st.subheader("Single Item Prediction")
    # Input form
    with st.form("prediction_form"):
        substance = st.selectbox("Substance", ['carbon dioxide', 'methane', 'nitrous oxide', 'other GHGs'])
        unit = st.selectbox("Unit", ['kg/2018 USD, purchaser price', 'kg CO2e/2018 USD, purchaser price'])
        source = st.selectbox("Source", ['Commodity', 'Industry'])
        supply_wo_margin = st.number_input("Supply Chain Emission Factors without Margins", min_value=0.0)
        margin = st.number_input("Margins of Supply Chain Emission Factors", min_value=0.0)
        dq_reliability = st.slider("DQ Reliability", 0.0, 1.0)
        dq_temporal = st.slider("DQ Temporal Correlation", 0.0, 1.0)
        dq_geo = st.slider("DQ Geographical Correlation", 0.0, 1.0)
        dq_tech = st.slider("DQ Technological Correlation", 0.0, 1.0)
        dq_data = st.slider("DQ Data Collection", 0.0, 1.0)
        # year = st.selectbox("Year", list(range(2010, 2017)))

        submit = st.form_submit_button("Predict")

    if submit:
        input_data = {
            'Substance': substance,
            'Unit': unit,
            'Supply Chain Emission Factors without Margins': supply_wo_margin,
            'Margins of Supply Chain Emission Factors': margin,
            'DQ ReliabilityScore of Factors without Margins': dq_reliability,
            'DQ TemporalCorrelation of Factors without Margins': dq_temporal,
            'DQ GeographicalCorrelation of Factors without Margins': dq_geo,
            'DQ TechnologicalCorrelation of Factors without Margins': dq_tech,
            'DQ DataCollection of Factors without Margins': dq_data,
            'Source': source,
            # 'Year': year
        }

        input_df = preprocess_input(pd.DataFrame([input_data]))
        input_scaled = scaler.transform(input_df)
        prediction = model.predict(input_scaled)

        st.success(f"Predicted Supply Chain Emission Factor with Margin: **{prediction[0]:.4f}**")

        # Visualizations
        st.markdown("---")
        st.header("Advanced Analytics")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Emission Intensity Gauge")
            # Estimate max value for gauge dynamically or use a fixed reasonable high value
            max_val = max(10.0, prediction[0] * 2) 
            fig_gauge = visualizer.plot_gauge(prediction[0], max_val=max_val, title="Predicted Factor")
            st.plotly_chart(fig_gauge, use_container_width=True)

        with col2:
            st.info("The sensitivity analysis below shows how the prediction changes as you vary each Data Quality (DQ) score from 0 (Poor) to 1 (Excellent), while keeping other inputs constant.")

        st.subheader("Sensitivity Analysis: DQ Scores Impact")
        fig_sensitivity = visualizer.plot_sensitivity_analysis(model, scaler, input_data, preprocess_input)
        st.plotly_chart(fig_sensitivity, use_container_width=True)

with tab2:
    st.subheader("Bulk Prediction Upload")
    st.write("Upload a CSV file containing multiple rows to predict emission factors for all of them at once.")
    
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.write("Preview of uploaded data:")
            st.dataframe(df.head())
            
            if st.button("Run Bulk Prediction"):
                # Copy df for processing to keep original for display
                process_df = df.copy()
                
                # Check for required columns
                required_cols = [
                    'Substance', 'Unit', 'Source', 
                    'Supply Chain Emission Factors without Margins', 
                    'Margins of Supply Chain Emission Factors',
                    'DQ ReliabilityScore of Factors without Margins',
                    'DQ TemporalCorrelation of Factors without Margins',
                    'DQ GeographicalCorrelation of Factors without Margins',
                    'DQ TechnologicalCorrelation of Factors without Margins',
                    'DQ DataCollection of Factors without Margins'
                ]
                
                missing_cols = [col for col in required_cols if col not in process_df.columns]
                
                if missing_cols:
                    st.error(f"Missing columns: {', '.join(missing_cols)}")
                else:
                    # Preprocess
                    try:
                        processed_df = preprocess_input(process_df[required_cols])
                        # Handle any mapping NaNs if necessary (optional)
                        
                        input_scaled = scaler.transform(processed_df)
                        predictions = model.predict(input_scaled)
                        
                        # Add predictions to original DF
                        df['Predicted Emission Factor'] = predictions
                        
                        st.success("Predictions generated successfully!")
                        st.dataframe(df)
                        
                        # Download button
                        csv = df.to_csv(index=False).encode('utf-8')
                        st.download_button(
                            "Download Results as CSV",
                            csv,
                            "ghg_predictions.csv",
                            "text/csv",
                            key='download-csv'
                        )
                        
                    except Exception as e:
                        st.error(f"Error during processing: {e}")
                        
        except Exception as e:
            st.error(f"Error reading file: {e}")
