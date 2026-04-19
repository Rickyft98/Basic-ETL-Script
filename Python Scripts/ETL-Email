import pandas as pd
import os
import numpy as np

# Disclaimer> This is a basic email cleaner and may not cover all edge cases.
# It does not use regex or find duplicates. It is designed for simplicity and clarity.
# Users may need to expand the VALID_TLDS set for more comprehensive validation.
#=============================

# Constants
INPUT_FILE = 'D&A-00911.csv' # Input CSV file
COLUMNS_TO_CLEAN = [1] # Column indices to clean
OUTPUT_COLUMNS = [0,1,2,3] # Column indices to include in output
# List of valid TLDs - you can expand this as needed
VALID_TLDS = {
    # Common generic TLDs
    'com', 'org', 'net', 'edu', 'gov', 'mil', 'int',
    # Country code TLDs
    've', 'us', 'uk', 'ca', 'au', 'de', 'fr', 'es', 'it', 'mx', 'br',
    'co', 'ar', 'cl', 'pe', 'ec', 'uy', 'py', 'bo',
    # Other common TLDs
    'io', 'ai', 'dev', 'app', 'tech', 'online', 'site', 'store', 'shop'
}

#==============================
# Function to clean a single email
def clean_email(email):
    if not email or str(email).strip() == "": return "NaN"
    email = str(email).strip().lower()
    
    # Must have exactly one @
    if email.count('@') != 1: return "NaN"
    
    local, domain = email.split('@')
    
    # Local part validation
    if not local or local.startswith('.') or local.endswith('.') or '..' in local: 
        return "NaN"
    
    # Domain must have at least one dot
    if '.' not in domain: return "NaN"
    
    # Domain structure validation
    if domain.startswith(('.', '-')) or domain.endswith(('.', '-')) or '..' in domain:
        return "NaN"
    
    # Extract and validate TLD (the part after the last dot)
    tld = domain.split('.')[-1]
          
    # Reject if TLD is not in our valid list
    if tld not in VALID_TLDS:
        return "NaN"
    
    return email

# Output file name
def generate_output_name(input_file):#
    base, ext = os.path.splitext(input_file)
    return f"{base}Cleaned{ext}"

# Process emails in DataFrame
def process_emails(input_file, clean_cols, output_cols=None):
    df = pd.read_csv(input_file)
    print(f"Processing: {input_file}")
    
    # Clean columns
    for idx in clean_cols:  # Iterate through columns to clean
        if idx < len(df.columns):
            col_name = df.columns[idx] # Get column name by index
            df[col_name] = df[col_name].apply(clean_email) # Apply cleaning function
    
    # Select output
    if output_cols: # If specific output columns are provided
        df = df.iloc[:, output_cols] # Select specified columns

    #Keep Only non NaN rows
    df = df.replace("NaN", np.nan) # Replace "NaN" strings with actual NaN
    df = df.dropna(subset=[df.columns[i] for i in clean_cols]) # Drop rows with NaN in cleaned columns
        
    # Save
    output_file = generate_output_name(input_file)
    df.to_csv(output_file, index=False)
    
    print(f"Saved: {output_file}")
    return df

#===============================
# Main
if __name__ == "__main__":
    df = process_emails(INPUT_FILE, COLUMNS_TO_CLEAN, OUTPUT_COLUMNS)
    print(f"Final shape: {df.shape}")
    print(f"Number of rows cleaned: {df.shape[0]}")
    print(df.head())