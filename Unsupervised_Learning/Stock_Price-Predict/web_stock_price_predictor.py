import streamlit as st
import pandas as pd
import numpy as np

from tensorflow.keras.models import load_model
import matplotlib.pyplot as plt
import yfinance as yf

st.title("Stock Price Predictor App")

stock = st.text_input("Enter The Stock ID", "GOOG")

from datetime import datetime
end = datetime.now()
start = datetime(end.year-10, end.month, end.day)

ticker = yf.Ticker(stock)
google_data = ticker.history(start=start, end=end)


if 'Adj Close' in google_data.columns:
    st.write("Using 'Adj Close' for analysis.")
    close_column_name = 'Adj Close'
else:
    st.write("Warning: 'Adj Close' not found. Using 'Close' for analysis.")
    close_column_name = 'Close'

st.subheader("Stock Data")
st.write(google_data.head()) 
try:
    model = load_model("Latest_stock_price_model.keras")
except Exception as e:
    st.error(f"Error loading model: {e}. Make sure 'Latest_stock_price_model.keras' is in the correct directory.")
    st.stop() 



splittting_len = int(len(google_data) * 0.7)

x_test = pd.DataFrame(google_data[close_column_name][splittting_len:])

def plot_graph(figsize, values, full_data, extra_data=0, extra_dataset=None, use_adj_close=True):
    fig = plt.figure(figsize=figsize)
    plt.plot(values, 'Orange', label='Moving Average')
  
    plot_col = 'Adj Close' if use_adj_close and 'Adj Close' in full_data.columns else 'Close'
    plt.plot(full_data[plot_col], 'b', label='Original Close Price')
    if extra_data and extra_dataset is not None:
        plt.plot(extra_dataset, 'g', label='Second Moving Average')
    plt.legend()
    plt.grid(True) 
    return fig


st.subheader(f'Original {close_column_name} Price and MA for 250 days')
google_data['MA_for_250_days'] = google_data[close_column_name].rolling(250).mean()

ma_250_plot_data = google_data['MA_for_250_days'].dropna()
st.pyplot(plot_graph((15, 6), ma_250_plot_data, google_data, use_adj_close=('Adj Close' in google_data.columns)))


st.subheader(f'Original {close_column_name} Price and MA for 200 days')
google_data['MA_for_200_days'] = google_data[close_column_name].rolling(200).mean()
ma_200_plot_data = google_data['MA_for_200_days'].dropna()
st.pyplot(plot_graph((15, 6), ma_200_plot_data, google_data, use_adj_close=('Adj Close' in google_data.columns)))


st.subheader(f'Original {close_column_name} Price and MA for 100 days')
google_data['MA_for_100_days'] = google_data[close_column_name].rolling(100).mean()
ma_100_plot_data = google_data['MA_for_100_days'].dropna()
st.pyplot(plot_graph((15, 6), ma_100_plot_data, google_data, use_adj_close=('Adj Close' in google_data.columns)))


st.subheader(f'Original {close_column_name} Price and MA for 100 days and MA for 250 days')
ma_250_plot_data_combined = google_data['MA_for_250_days'].dropna() 
st.pyplot(plot_graph((15, 6), ma_100_plot_data, google_data, 1, ma_250_plot_data_combined, use_adj_close=('Adj Close' in google_data.columns)))


from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler(feature_range=(0, 1))

x_test_for_scaling = x_test.copy()

x_test_for_scaling = x_test_for_scaling.dropna()

if x_test_for_scaling.empty:
    st.error("Error: Test data is empty after removing NaNs. Adjust splitting_len or data range.")
    st.stop()


scaled_data = scaler.fit_transform(x_test_for_scaling[[close_column_name]])

x_data = []
y_data = []

if len(scaled_data) < 100:
    st.error("Error: Not enough test data for 100-day prediction window after scaling.")
    st.stop()

for i in range(100, len(scaled_data)):
    x_data.append(scaled_data[i-100:i])
    y_data.append(scaled_data[i])

x_data, y_data = np.array(x_data), np.array(y_data)

if x_data.ndim == 2: 
    x_data = np.expand_dims(x_data, axis=-1)

predictions = model.predict(x_data)

inv_pre = scaler.inverse_transform(predictions)
inv_y_test = scaler.inverse_transform(y_data)

ploting_data = pd.DataFrame(
    {
        'original_test_data': inv_y_test.reshape(-1),
        'predictions': inv_pre.reshape(-1)
    },
    
    index = google_data.index[splittting_len + 100 : splittting_len + 100 + len(inv_y_test)]
)

st.subheader("Original values vs Predicted values (DataFrame)")
st.write(ploting_data)

st.subheader('Original Close Price vs Predicted Close Price (Plot)')
fig = plt.figure(figsize=(15, 6))


full_plot_series = google_data[close_column_name].copy() 

plt.plot(full_plot_series.index[:splittting_len + 100], full_plot_series.iloc[:splittting_len + 100], label="Data - Not Used for Direct Prediction")
plt.plot(ploting_data.index, ploting_data['original_test_data'], label="Original Test Data")
plt.plot(ploting_data.index, ploting_data['predictions'], label="Predicted Test Data")

plt.legend()
plt.grid(True)
plt.title(f"{stock} Stock Price: Original vs. Predicted")
plt.xlabel("Date")
plt.ylabel("Price")
st.pyplot(fig)