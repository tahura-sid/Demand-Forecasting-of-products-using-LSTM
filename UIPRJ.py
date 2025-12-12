# import pandas as pd
# import numpy as np
# import plotly.graph_objects as go
# import plotly.express as px
# import streamlit as st
# import torch
# import torch.nn as nn
# from torch.utils.data import Dataset, DataLoader
# from sklearn.preprocessing import MinMaxScaler
# from copy import deepcopy as dc
# from sklearn.metrics import mean_absolute_error, mean_squared_error
# import time

# # Load and prepare data
# def load_data(file):
#     data = pd.read_csv(file)
#     data['Date'] = pd.to_datetime(data['Date'])
#     return data[['Date', 'Close']]

# # Prepare data for LSTM
# def prepare_dataframe_for_lstm(df, n_steps):
#     df = dc(df)
#     df.set_index('Date', inplace=True)
#     for i in range(1, n_steps + 1):
#         df[f'Close(t-{i})'] = df['Close'].shift(i)
#     df.dropna(inplace=True)
#     return df

# lookback = 7

# # Streamlit UI
# st.title("LSTM Stock Price Prediction Dashboard")

# # File uploader
# uploaded_file = st.file_uploader("Upload Test Data CSV", type="csv")
# if uploaded_file:
#     # Load and prepare the uploaded data
#     data = load_data(uploaded_file)

#     shifted_df = prepare_dataframe_for_lstm(data, lookback)

#     # Scale data
#     scaler = MinMaxScaler(feature_range=(-1, 1))
#     shifted_df_as_np = scaler.fit_transform(shifted_df.to_numpy())
#     X = shifted_df_as_np[:, 1:]
#     y = shifted_df_as_np[:, 0]

#     X = dc(np.flip(X, axis=1))
#     split_index = int(len(X) * 0.95)
#     X_train, X_test = X[:split_index], X[split_index:]
#     y_train, y_test = y[:split_index], y[split_index:]

#     X_train = X_train.reshape((-1, lookback, 1))
#     X_test = X_test.reshape((-1, lookback, 1))
#     y_train = y_train.reshape((-1, 1))
#     y_test = y_test.reshape((-1, 1))

#     X_train = torch.tensor(X_train).float()
#     y_train = torch.tensor(y_train).float()
#     X_test = torch.tensor(X_test).float()
#     y_test = torch.tensor(y_test).float()

#     # Dataset class
#     class TimeSeriesDataset(Dataset):
#         def __init__(self, X, y):
#             self.X = X
#             self.y = y

#         def __len__(self):
#             return len(self.X)

#         def __getitem__(self, i):
#             return self.X[i], self.y[i]

#     test_dataset = TimeSeriesDataset(X_test, y_test)
#     test_loader = DataLoader(test_dataset, batch_size=16, shuffle=False)

#     # LSTM model
#     class LSTM(nn.Module):
#         def __init__(self, input_size, hidden_size, num_stacked_layers):
#             super().__init__()
#             self.hidden_size = hidden_size
#             self.num_stacked_layers = num_stacked_layers
#             self.lstm = nn.LSTM(input_size, hidden_size, num_stacked_layers, batch_first=True)
#             self.fc = nn.Linear(hidden_size, 1)

#         def forward(self, x):
#             batch_size = x.size(0)
#             h0 = torch.zeros(self.num_stacked_layers, batch_size, self.hidden_size).to(device)
#             c0 = torch.zeros(self.num_stacked_layers, batch_size, self.hidden_size).to(device)
#             out, _ = self.lstm(x, (h0, c0))
#             out = self.fc(out[:, -1, :])
#             return out

#     # Load pre-trained model
#     device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
#     model = LSTM(1, 4, 1).to(device)
#     model.load_state_dict(torch.load('lstm_model.pth'))
#     model.eval()  # Set model to evaluation mode

#     # Make predictions on the test set
#     with torch.no_grad():
#         test_predictions = model(X_test.to(device)).cpu().numpy()

#     # Inverse transform the predictions and actual values
#     dummies = np.zeros((X_test.shape[0], lookback + 1))
#     dummies[:, 0] = test_predictions.flatten()
#     dummies = scaler.inverse_transform(dummies)
#     test_predictions_inverse = dummies[:, 0]

#     dummies = np.zeros((X_test.shape[0], lookback + 1))
#     dummies[:, 0] = y_test.flatten()
#     dummies = scaler.inverse_transform(dummies)
#     actual_values_inverse = dummies[:, 0]

#     # Prepare test data for saving
#     test_data_df = pd.DataFrame({
#         'Date': data['Date'].iloc[split_index + lookback:].values,
#         'Actual Close': actual_values_inverse,
#         'Predicted Close': test_predictions_inverse
#     })

    
#     # Plotting with Plotly

#     # Line Chart: Actual vs Predicted Prices
#     chart_placeholder = st.empty()

#     fig = go.Figure()

# # Initial Plot
#     fig.add_trace(go.Scatter(
#         x=test_data_df['Date'], 
#         y=test_data_df['Actual Close'], 
#         mode='lines', 
#         name='Actual Close', 
#         line=dict(color='blue')
#     ))

#     fig.add_trace(go.Scatter(
#         x=test_data_df['Date'], 
#         y=test_data_df['Predicted Close'], 
#         mode='lines', 
#         name='Predicted Close', 
#         line=dict(color='red', dash='dot')
#     ))

#     fig.update_layout(
#         title="LSTM Predictions vs Actual Prices",
#         xaxis_title="Date",
#         yaxis_title="Total stocks sold",
#         legend_title="Legend",
#         template="plotly_dark"
#     )

#     # Display the initial plot in the placeholder
#     chart_placeholder.plotly_chart(fig)

#     # Simulate live updates (for demo purposes, we update every 2 seconds)
#     for i in range(1, len(test_data_df) + 1):
#         updated_fig = go.Figure()

#         updated_fig.add_trace(go.Scatter(
#             x=test_data_df['Date'][:i], 
#             y=test_data_df['Actual Close'][:i], 
#             mode='lines', 
#             name='Actual Close', 
#             line=dict(color='blue')
#         ))

#         updated_fig.add_trace(go.Scatter(
#             x=test_data_df['Date'][:i], 
#             y=test_data_df['Predicted Close'][:i], 
#             mode='lines', 
#             name='Predicted Close', 
#             line=dict(color='red', dash='dot')
#         ))

#         updated_fig.update_layout(
#             title="LSTM Predictions vs Actual Prices (Live)",
#             xaxis_title="Date",
#             yaxis_title="Price",
#             legend_title="Legend",
#             template="plotly_dark"
#         )

#         # Update the chart in the placeholder
#         chart_placeholder.plotly_chart(updated_fig)

#         # Sleep for 1 second to simulate "live" updates
#         time.sleep(1)

#     # Pie Chart: Distribution of Stock Prices
#     st.write("### Stock Price Distribution (Pie Chart)")
#     price_bins = pd.cut(data['Close'], bins=5)

#     # Convert the Interval objects to strings
#     price_bins_str = price_bins.astype(str)

#     # Count the occurrences of each bin
#     pie_data = price_bins_str.value_counts().reset_index()
#     pie_data.columns = ['Price Range', 'Count']

#     # Create the pie chart
#     pie_fig = px.pie(pie_data, names='Price Range', values='Count', title="Stock Price Distribution")
#     st.plotly_chart(pie_fig)


#    # Bar Chart: Monthly Average Stock Price
#     st.write("### Monthly Average Stocks Sold (Bar Chart)")
#     # Convert 'Date' to Period (monthly)
#     data['Month'] = data['Date'].dt.to_period('M')

#     # Group by month and calculate average price
#     monthly_avg = data.groupby('Month')['Close'].mean().reset_index()

#     # Convert the 'Month' Period to a string (or datetime)
#     monthly_avg['Month'] = monthly_avg['Month'].dt.strftime('%Y-%m')

#     # Create the bar chart
#     bar_fig = px.bar(monthly_avg, x='Month', y='Close', title="Monthly Average Stock Price")
#     st.plotly_chart(bar_fig)

#     # Histogram: Distribution of Stock Prices
#     st.write("### Distribution of Stock Prices (Histogram)")
#     hist_fig = px.histogram(data, x='Close', nbins=20, title="Histogram of Close Prices")
#     st.plotly_chart(hist_fig)








### UPDATED 


import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st
import torch
import torch.nn as nn
from sklearn.preprocessing import MinMaxScaler
from copy import deepcopy as dc
import time

# Load and prepare data
def load_data(file):
    data = pd.read_csv(file)
    data['Date'] = pd.to_datetime(data['Date'])
    return data[['Date', 'Close']]

# Prepare data for LSTM
def prepare_dataframe_for_lstm(df, n_steps):
    df = dc(df)
    df.set_index('Date', inplace=True)
    for i in range(1, n_steps + 1):
        df[f'Close(t-{i})'] = df['Close'].shift(i)
    df.dropna(inplace=True)
    return df

lookback = 7

# Streamlit UI
st.title("LSTM Demand Forecasting of Products Dashboard")

# File uploader
uploaded_file = st.file_uploader("Upload Test Data CSV", type="csv")
if uploaded_file:
    # Load and prepare the uploaded data
    data = load_data(uploaded_file)
    shifted_df = prepare_dataframe_for_lstm(data, lookback)

    # Scale data
    scaler = MinMaxScaler(feature_range=(-1, 1))
    shifted_df_as_np = scaler.fit_transform(shifted_df.to_numpy())
    X = shifted_df_as_np[:, 1:]
    y = shifted_df_as_np[:, 0]
    X = dc(np.flip(X, axis=1))
    X = X.reshape((-1, lookback, 1))
    X_tensor = torch.tensor(X).float()

    # LSTM model
    class LSTM(nn.Module):
        def __init__(self, input_size, hidden_size, num_stacked_layers):
            super().__init__()
            self.hidden_size = hidden_size
            self.num_stacked_layers = num_stacked_layers
            self.lstm = nn.LSTM(input_size, hidden_size, num_stacked_layers, batch_first=True)
            self.fc = nn.Linear(hidden_size, 1)

        def forward(self, x):
            batch_size = x.size(0)
            h0 = torch.zeros(self.num_stacked_layers, batch_size, self.hidden_size).to(device)
            c0 = torch.zeros(self.num_stacked_layers, batch_size, self.hidden_size).to(device)
            out, _ = self.lstm(x, (h0, c0))
            out = self.fc(out[:, -1, :])
            return out

    # Load pre-trained model
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = LSTM(1, 4, 1).to(device)
    model.load_state_dict(torch.load('lstm_model.pth'))
    model.eval()

    # Make predictions
    with torch.no_grad():
        predictions = model(X_tensor.to(device)).cpu().numpy()

    # Inverse transform predictions
    dummies = np.zeros((X_tensor.shape[0], lookback + 1))
    dummies[:, 0] = predictions.flatten()
    predictions_inverse = scaler.inverse_transform(dummies)[:, 0]

    # Prepare DataFrame for visualization
    forecast_df = pd.DataFrame({
        'Date': data['Date'].iloc[lookback:],
        'Predicted Close': predictions_inverse
    })

    # Live Plot
    chart_placeholder = st.empty()
    fig = go.Figure()
    for i in range(1, len(forecast_df) + 1):
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=forecast_df['Date'][:i], y=forecast_df['Predicted Close'][:i], mode='lines', name='Predicted Close', line=dict(color='red', dash='dot')))
        fig.update_layout(title="LSTM Forecast (Live)", xaxis_title="Date", yaxis_title="Price", template="plotly_dark")
        chart_placeholder.plotly_chart(fig)
        time.sleep(0.2)

    # Stock Price Distribution Pie Chart
    st.write("### Stock Price Distribution (Pie Chart)")
    price_bins_str = pd.cut(data['Close'], bins=5).astype(str)
    pie_data = price_bins_str.value_counts().reset_index()
    pie_data.columns = ['Price Range', 'Count']
    pie_fig = px.pie(pie_data, names='Price Range', values='Count', title="Stock Price Distribution")
    st.plotly_chart(pie_fig)

    # Monthly Average Stock Price Bar Chart
    st.write("### Monthly Average Stocks Sold (Bar Chart)")
    data['Month'] = data['Date'].dt.strftime('%Y-%m')
    monthly_avg = data.groupby('Month')['Close'].mean().reset_index()
    bar_fig = px.bar(monthly_avg, x='Month', y='Close', title="Monthly Average Stock Price")
    st.plotly_chart(bar_fig)

    # Histogram of Stock Prices
    st.write("### Distribution of Stock Prices (Histogram)")
    hist_fig = px.histogram(data, x='Close', nbins=20, title="Histogram of Close Prices")
    st.plotly_chart(hist_fig)
