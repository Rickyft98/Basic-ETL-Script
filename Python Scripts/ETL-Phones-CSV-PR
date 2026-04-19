import pandas as pd
import re
import os
import numpy as np

# United States country code (global constant)
US_COUNTRY_CODE = '1'

# Complete list of all US area codes (as of 2024) - GLOBAL
ALL_US_AREA_CODES = {
    # Northeast
    '201', '202', '203', '204', '205', '206', '207', '208', '209', '210',
    '212', '213', '214', '215', '216', '217', '218', '219', '220', '223',
    '224', '225', '227', '228', '229', '231', '234', '239', '240', '248',
    '251', '252', '253', '254', '256', '260', '262', '267', '269', '270',
    '272', '274', '276', '281', '283', '301', '302', '303', '304', '305',
    '307', '308', '309', '310', '312', '313', '314', '315', '316', '317',
    '318', '319', '320', '321', '323', '325', '326', '327', '330', '331',
    '332', '334', '336', '337', '339', '340', '341', '346', '347', '351',
    '352', '360', '361', '364', '385', '386', '401', '402', '404', '405',
    '406', '407', '408', '409', '410', '412', '413', '414', '415', '417',
    '419', '423', '424', '425', '430', '432', '434', '435', '440', '441',
    '442', '443', '445', '447', '448', '458', '463', '464', '469', '470',
    '475', '478', '479', '480', '484', '501', '502', '503', '504', '505',
    '507', '508', '509', '510', '512', '513', '515', '516', '517', '518',
    '520', '530', '531', '534', '539', '540', '541', '551', '559', '561',
    '562', '563', '564', '567', '570', '571', '573', '574', '575', '580',
    '585', '586', '601', '602', '603', '605', '606', '607', '608', '609',
    '610', '612', '614', '615', '616', '617', '618', '619', '620', '623',
    '626', '628', '629', '630', '631', '636', '640', '641', '646', '650',
    '651', '657', '659', '660', '661', '662', '667', '669', '678', '680',
    '681', '682', '689', '701', '702', '703', '704', '706', '707', '708',
    '712', '713', '714', '715', '716', '717', '718', '719', '720', '724',
    '725', '726', '727', '728', '731', '732', '734', '737', '740', '743',
    '747', '754', '757', '760', '762', '763', '765', '769', '770', '772',
    '773', '774', '775', '779', '781', '785', '786', '787', '801', '802',
    '803', '804', '805', '806', '808', '810', '812', '813', '814', '815',
    '816', '817', '818', '828', '830', '831', '832', '838', '839', '840',
    '843', '845', '847', '848', '850', '854', '856', '857', '858', '859',
    '860', '862', '863', '864', '865', '870', '872', '878', '901', '903',
    '904', '906', '907', '908', '909', '910', '912', '913', '914', '915',
    '916', '917', '918', '919', '920', '925', '928', '929', '930', '931',
    '934', '936', '937', '938', '940', '941', '947', '948', '949', '951',
    '952', '954', '956', '959', '970', '971', '972', '973', '975', '978',
    '979', '980', '984', '985', '986', '989',
    
    # Additional/alternative codes
    '205', '251', '256', '334', '659', '938',  # Alabama
    '907',  # Alaska
    '480', '520', '602', '623', '928',  # Arizona
    '327', '479', '501', '870',  # Arkansas
    '209', '213', '310', '323', '341', '408', '415', '424', '442', '510',
    '530', '559', '562', '619', '626', '628', '650', '657', '661', '669',
    '707', '714', '747', '760', '805', '818', '820', '831', '840', '858',
    '909', '916', '925', '949', '951',  # California
    '303', '719', '720', '970', '983',  # Colorado
    '203', '475', '860', '959',  # Connecticut
    '302',  # Delaware
    '202', '771',  # Washington DC
    '239', '305', '321', '352', '386', '407', '448', '561', '689', '727',
    '754', '772', '786', '813', '850', '863', '904', '941', '954',  # Florida
    '229', '404', '470', '478', '678', '706', '762', '770', '912', '943',  # Georgia
    '808',  # Hawaii
    '208', '986',  # Idaho
    '217', '224', '309', '312', '331', '447', '464', '618', '630', '708',
    '773', '779', '815', '847', '861', '872',  # Illinois
    '219', '260', '317', '463', '574', '765', '812', '930',  # Indiana
    '319', '515', '563', '641', '712',  # Iowa
    '316', '620', '785', '913',  # Kansas
    '270', '364', '502', '606', '859',  # Kentucky
    '225', '318', '337', '504', '985',  # Louisiana
    '207',  # Maine
    '227', '301', '410', '443', '667',  # Maryland
    '339', '351', '413', '508', '617', '774', '781', '857', '978',  # Massachusetts
    '231', '248', '269', '313', '517', '586', '616', '734', '810', '906',
    '947', '989',  # Michigan
    '218', '320', '507', '612', '651', '763', '952',  # Minnesota
    '228', '601', '662', '769',  # Mississippi
    '235', '314', '417', '557', '573', '636', '660', '816',  # Missouri
    '406',  # Montana
    '308', '402', '531',  # Nebraska
    '702', '725', '775',  # Nevada
    '603',  # New Hampshire
    '201', '551', '609', '640', '732', '848', '856', '862', '908', '973',  # New Jersey
    '505', '575',  # New Mexico
    '212', '315', '332', '347', '516', '518', '585', '607', '631', '646',
    '680', '716', '718', '838', '845', '914', '917', '929', '934',  # New York
    '252', '336', '704', '743', '828', '910', '919', '980', '984',  # North Carolina
    '701',  # North Dakota
    '216', '220', '234', '330', '380', '419', '440', '513', '567', '614',
    '740', '937',  # Ohio
    '405', '539', '572', '580',  # Oklahoma
    '458', '503', '541', '971',  # Oregon
    '215', '223', '267', '272', '412', '445', '484', '570', '610', '717',
    '724', '814', '835', '878',  # Pennsylvania
    '401',  # Rhode Island
    '803', '839', '843', '854', '864',  # South Carolina
    '605',  # South Dakota
    '423', '615', '629', '731', '865', '901', '931',  # Tennessee
    '210', '214', '254', '281', '325', '326', '346', '361', '409', '430',
    '432', '469', '512', '682', '713', '726', '737', '806', '817', '830',
    '832', '903', '915', '936', '940', '945', '956', '972', '979',  # Texas
    '385', '435', '801',  # Utah
    '802',  # Vermont
    '276', '434', '540', '571', '703', '757', '804', '826', '948',  # Virginia
    '206', '253', '360', '425', '509', '564',  # Washington
    '304', '681',  # West Virginia
    '262', '274', '414', '534', '608', '715', '920',  # Wisconsin
    '307',  # Wyoming
    
    # Territories
    '340',  # US Virgin Islands
    '671',  # Guam
    '670',  # Northern Mariana Islands
    '684',  # American Samoa
    
    # Toll-free and special codes
    '800', '822', '833', '844', '855', '866', '877', '888'
}

#==============================
# Function to extract and clean multiple phone numbers from a single cell
def extract_phones_us(text):
    """Extract multiple phone numbers from a single cell"""
    if pd.isna(text):
        return []
    
    # Convert to string
    text = str(text)
    
    # Common separators: commas, slashes, spaces, semicolons, pipes, etc.
    separators = r'[,/;|\s]+'
    text = re.sub(separators, '|', text)
    
    # Split by the standard separator
    potential_numbers = text.split('|')
    
    valid_phones = []
    
    for potential in potential_numbers:
        # Clean each potential number
        phone = clean_single_phone_us(potential)
        if phone is not np.nan:
            valid_phones.append(phone)
    
    return valid_phones

# Function to clean a single phone number
def clean_single_phone_us(phone_str):
    """Clean a single US phone number"""
    if pd.isna(phone_str) or not str(phone_str).strip():
        return np.nan
    
    # Remove all non-digit characters
    digits = re.sub(r'\D', '', str(phone_str))
    
    if not digits:
        return np.nan
    
    # Handle US country code
    if digits.startswith('1') and len(digits) == 11:
        digits = digits[1:]  # Remove US country code
    
    # Handle numbers with more than 10 digits
    if len(digits) > 10:
        # Try to extract a valid 10-digit US number
        for i in range(len(digits) - 9):
            candidate = digits[i:i+10]
            if candidate[:3] in ALL_US_AREA_CODES:
                digits = candidate
                break
        else:
            # If no valid pattern found, take last 10 digits as fallback
            digits = digits[-10:]
    
    # Remove any remaining leading zeros
    digits = digits.lstrip('0')
    
    # Check length - must be exactly 10 digits for US numbers
    if len(digits) != 10:
        return np.nan
    
    # Validate area code against complete US list
    area_code = digits[:3]
    if area_code not in ALL_US_AREA_CODES:
        return np.nan
    
    return digits

# Function to format phone number as 5551234567 (no separators)
def format_phone(phone):
    """Format phone number without any separators"""
    if pd.isna(phone) or phone == '':
        return np.nan
    return str(phone)

# Function to decide how to handle multiple numbers
def handle_multiple_numbers(phones, strategy='first'):
    """
    Handle multiple phone numbers found in a single cell
    
    Strategies:
    - 'first': return the first valid number
    - 'all_as_string': return all numbers concatenated with comma
    - 'list': return as Python list (may not work well with CSV)
    - 'count': return count of valid numbers found
    """
    if not phones:
        return np.nan
    
    if strategy == 'first':
        return format_phone(phones[0])
    elif strategy == 'all_as_string':
        return ','.join([format_phone(p) for p in phones])
    elif strategy == 'list':
        return phones
    elif strategy == 'count':
        return len(phones)
    else:
        return format_phone(phones[0])

# Main cleaning function for DataFrame
def clean_phone_us(phone, multiple_strategy='first'):
    """
    Clean phone number(s) in a cell for US numbers
    
    Args:
        phone: The phone data to clean
        multiple_strategy: How to handle multiple numbers found
    """
    # Extract all valid phones
    valid_phones = extract_phones_us(phone)
    
    # Handle based on strategy
    return handle_multiple_numbers(valid_phones, multiple_strategy)

# Output file name
def generate_output_name(input_file):
    """Generate output filename with 'Cleaned' suffix"""
    base, ext = os.path.splitext(input_file)
    return f"{base}Cleaned{ext}"

# Process phones in DataFrame
def process_phones_us(input_file, clean_cols, output_cols=None, multiple_strategy='first'):
    """
    Process US phone numbers in a CSV file
    
    Args:
        input_file: Path to input CSV file
        clean_cols: List of column indices to clean
        output_cols: List of column indices to include in output (None = all columns)
        multiple_strategy: Strategy for handling multiple numbers per cell
    """
    df = pd.read_csv(input_file)
    print(f"Processing: {input_file}")
    print(f"Total rows: {len(df)}")
    print(f"Using strategy: {multiple_strategy}")
    
    # Clean columns
    for idx in clean_cols:
        if idx < len(df.columns):
            col_name = df.columns[idx]
            print(f"Cleaning column: {col_name} (index {idx})")
            
            # Apply cleaning function with strategy
            df[col_name] = df[col_name].apply(
                lambda x: clean_phone_us(x, multiple_strategy)
            )
    
    # Select output columns
    if output_cols:
        selected_columns = []
        for idx in output_cols:
            if idx < len(df.columns):
                selected_columns.append(df.columns[idx])
        if selected_columns:
            df = df[selected_columns]
    
    # Remove rows with NaN in the cleaned phone columns (optional)
    # Uncomment the following lines if you want to drop rows with invalid phones
    
    # Save
    output_file = generate_output_name(input_file)
    df.to_csv(output_file, index=False)
    
    print(f"\nSaved: {output_file}")
    print(f"Valid US phone numbers found: {len(df)}")
    return df


#===============================
# Main execution (only runs when script is executed directly)
if __name__ == "__main__":
    # Constants for direct execution
    INPUT_FILE = 'Test.csv'  # Input CSV file
    COLUMNS_TO_CLEAN = [3,4]  # Column indices to clean
    OUTPUT_COLUMNS = []  # Column indices to include in output (empty = all columns)
    
    # Available strategies:
    # - 'first': only the first number (default)
    # - 'all_as_string': all numbers separated by commas
    # - 'count': count of valid numbers
    # - 'list': as Python list
    
    STRATEGY = 'all_as_string'  # Change this as needed
    
    df = process_phones_us(INPUT_FILE, COLUMNS_TO_CLEAN, OUTPUT_COLUMNS, multiple_strategy=STRATEGY)