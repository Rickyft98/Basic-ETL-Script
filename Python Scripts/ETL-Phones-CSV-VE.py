import pandas as pd
import re
import os
import numpy as np

# Global constants
VALID_CODES = {'412', '414', '416', '424', '426', '422','251','254','253','254','239','241'} # Venezuelan phone area codes

#==============================
# Function to clean a single phone number
def clean_phone(phone):
    # Return NaN if input is null
    if pd.isna(phone):
        return np.nan
    
    # Remove all non-digit characters
    digits = re.sub(r'\D', '', str(phone))
    
    # Return NaN if no digits remain
    if not digits:
        return np.nan
    
    # Remove Venezuelan country code if present (58)
    if digits.startswith('58'):
        digits = digits[2:]
    
    # Remove leading zeros
    digits = digits.lstrip('0')

 
    
    # Return NaN if less than 10 digits after cleaning
    if len(digits) < 10:
        return np.nan
    
    # Take first 10 digits as candidate phone number
    candidate = digits[:10]
    
    # Validate area code (first 3 digits)
    return candidate if candidate[:3] in VALID_CODES else np.nan

# Generate output filename with "Cleaned" suffix
def generate_output_name(input_file):
    base, ext = os.path.splitext(input_file)
    return f"{base}Cleaned{ext}"

# Process phone numbers in CSV file
def process_phones(input_file, clean_cols, output_cols=None):
    # Read input CSV file
    df = pd.read_csv(input_file)
    print(f"Processing: {input_file}")
    
    # Clean specified columns
    for idx in clean_cols:
        if idx < len(df.columns):
            col_name = df.columns[idx]
            df[col_name] = df[col_name].apply(clean_phone)
    
    # Select only specified columns for output (if provided)
    if output_cols:
        df = df.iloc[:, output_cols]
    
    # Infer object types without copying
    df = df.infer_objects(copy=False)
    
    # Generate output filename and save
    output_file = generate_output_name(input_file)
    df.to_csv(output_file, index=False)
    
    print(f"Saved: {output_file}")
    return df


#===============================
# Main execution (only runs when script is executed directly)
if __name__ == "__main__":
    # Configuration constants
    INPUT_FILE = 'Test.csv'      # Input CSV file
    COLUMNS_TO_CLEAN = [4]          # Column indices to clean
    OUTPUT_COLUMNS = []          # Column indices to include in output
    
    # Process the file
    df = process_phones(INPUT_FILE, COLUMNS_TO_CLEAN, OUTPUT_COLUMNS)

    '''
    # Drop rows with NaN in any of the cleaned columns
    columns_to_check = [df.columns[i] for i in COLUMNS_TO_CLEAN]
    df = df.dropna(subset=columns_to_check)
    '''

    # Display results
    print(f"Final shape: {df.shape}")
    print(df.head())