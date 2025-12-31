
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

def plot_gauge(value, min_val=0, max_val=5, title="Emission Factor"):
    """
    Creates a gauge chart for the emission factor.
    """
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': title},
        gauge = {
            'axis': {'range': [None, max_val]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, max_val*0.33], 'color': "lightgreen"},
                {'range': [max_val*0.33, max_val*0.66], 'color': "yellow"},
                {'range': [max_val*0.66, max_val], 'color': "salmon"}],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': value}}))
    return fig

def plot_sensitivity_analysis(model, scaler, base_input_data, preprocessor_func):
    """
    Plots how changing DQ scores affects the prediction.
    """
    dq_features = [
        'DQ ReliabilityScore of Factors without Margins',
        'DQ TemporalCorrelation of Factors without Margins',
        'DQ GeographicalCorrelation of Factors without Margins',
        'DQ TechnologicalCorrelation of Factors without Margins',
        'DQ DataCollection of Factors without Margins'
    ]
    
    results = []
    
    # Range of DQ scores to test
    dq_range = np.linspace(0, 1, 20)
    
    for feature in dq_features:
        for val in dq_range:
            # Create a copy of the base input
            temp_input = base_input_data.copy()
            # Update the specific feature
            temp_input[feature] = val
            
            # Preprocess and Scale
            temp_df = pd.DataFrame([temp_input])
            temp_processed = preprocessor_func(temp_df)
            temp_scaled = scaler.transform(temp_processed)
            
            # Predict
            pred = model.predict(temp_scaled)[0]
            
            results.append({
                'DQ Feature': feature.replace('DQ ', '').replace(' of Factors without Margins', ''), # Shorten name for plot
                'Score': val,
                'Predicted Emission': pred
            })
            
    df_results = pd.DataFrame(results)
    
    fig = px.line(df_results, x='Score', y='Predicted Emission', color='DQ Feature',
                  title='Sensitivity Analysis: Impact of DQ Scores on Emission Factor',
                  markers=True)
    fig.update_layout(hovermode="x unified")
    
    return fig
