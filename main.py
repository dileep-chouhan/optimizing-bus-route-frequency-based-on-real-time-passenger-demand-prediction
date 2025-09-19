import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
# --- 1. Synthetic Data Generation ---
# Generate synthetic data for bus route passenger counts
np.random.seed(42)  # for reproducibility
num_days = 365
dates = pd.date_range(start='2024-01-01', periods=num_days)
passenger_counts = np.random.poisson(lam=150 + 50 * np.sin(2 * np.pi * np.arange(num_days) / 365), size=num_days) #Simulate seasonality
route_data = pd.DataFrame({'Date': dates, 'Passengers': passenger_counts})
# Add some random noise to simulate unexpected events
noise = np.random.normal(0, 20, num_days)
route_data['Passengers'] += noise
route_data['Passengers'] = route_data['Passengers'].clip(lower=0) #Ensure no negative passenger counts
# --- 2. Data Analysis and Prediction ---
# Fit a curve to the data to predict future demand (simple sinusoidal model for demonstration)
def sinusoidal_model(x, amp, freq, phase, offset):
    return amp * np.sin(2 * np.pi * freq * x + phase) + offset
x_data = np.arange(num_days)
y_data = route_data['Passengers']
params, covariance = curve_fit(sinusoidal_model, x_data, y_data, p0=[50, 1/365, 0, 150]) #Initial guess for parameters
# Predict passenger counts for the next 30 days
future_x = np.arange(num_days, num_days + 30)
predicted_counts = sinusoidal_model(future_x, *params)
predicted_data = pd.DataFrame({'Date': pd.date_range(start='2025-01-01', periods=30), 'Passengers': predicted_counts})
# --- 3. Visualization ---
plt.figure(figsize=(12, 6))
plt.plot(route_data['Date'], route_data['Passengers'], label='Observed Passenger Counts')
plt.plot(predicted_data['Date'], predicted_data['Passengers'], label='Predicted Passenger Counts', linestyle='--')
plt.xlabel('Date')
plt.ylabel('Passenger Count')
plt.title('Bus Route Passenger Count Prediction')
plt.legend()
plt.grid(True)
plt.tight_layout()
# Save the plot to a file
output_filename = 'passenger_count_prediction.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
# --- 4. Optimization (Illustrative) ---
#  In a real-world scenario, this section would involve a more sophisticated optimization algorithm 
#  to determine optimal bus frequencies based on predicted passenger counts, considering factors like 
#  bus capacity, operational costs, and service level targets.  This is a simplified example.
# Example:  A simple rule-based approach to adjust frequency based on predicted counts
# This is a placeholder and needs to be replaced with a proper optimization algorithm.
def adjust_frequency(predicted_count):
    if predicted_count > 200:
        return "Increase Frequency"
    elif predicted_count < 100:
        return "Decrease Frequency"
    else:
        return "Maintain Frequency"
predicted_data['Frequency_Recommendation'] = predicted_data['Passengers'].apply(adjust_frequency)
print("\nFrequency Recommendations for the next 30 days:")
print(predicted_data[['Date', 'Passengers', 'Frequency_Recommendation']])