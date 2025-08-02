import pandas as pd
import joblib

# Load the encoder and scaler that were saved during training
encoder = joblib.load("encoder.joblib")       # This is your OneHotEncoder or similar
scaler = joblib.load("scaler.joblib")         # This is your StandardScaler or similar

# Define the columns that need encoding
columns_to_encode = ['Geography', 'Gender']

def preprocess_input(raw_input):
    """
    Takes raw input (dict), encodes categorical variables,
    scales all features, and returns processed input for prediction.
    """
    # Convert to DataFrame
    input_df = pd.DataFrame([raw_input])

    # Drop target column if present
    if 'Exited' in input_df.columns:
        input_df = input_df.drop(columns=['Exited'])

    # Encode categorical columns
    encoded_input = encoder.transform(input_df[columns_to_encode])
    encoded_df = pd.DataFrame(encoded_input, columns=encoder.get_feature_names_out(columns_to_encode))

    # Combine numeric and encoded categorical columns
    processed_input = pd.concat([
        input_df.drop(columns=columns_to_encode).reset_index(drop=True),
        encoded_df.reset_index(drop=True)
    ], axis=1)

    # Scale the input
    scaled_input = scaler.transform(processed_input)

    return scaled_input
