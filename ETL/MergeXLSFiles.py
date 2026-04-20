import pandas as pd
import os

def merge_xls_files(folder_path="XLS", output_file="merged_tables.csv"):
    """
    Merge all XLS files with HTML tables from a folder into a single CSV file.
    """

    
    # Check if folder exists
    if not os.path.exists(folder_path):
        raise FileNotFoundError(f"Folder '{folder_path}' does not exist")
    
    # Get all .xls files (case insensitive)
    files = [f for f in os.listdir(folder_path) if f.lower().endswith('.xls')]
    
    if not files:
        raise FileNotFoundError(f"No .xls files found in folder '{folder_path}'")
    
    # List to store all DataFrames
    all_tables = []
    
    # Process each file
    for file in files:
        file_path = os.path.join(folder_path, file)
        
        try:
            # Read HTML tables from the file
            tables = pd.read_html(file_path)
            
            if tables:
                # Take the first table
                df = tables[0].copy()
                df['source_file'] = file  # Add source file name
                all_tables.append(df)
                
        except Exception as e:
            # You can choose to skip problematic files or raise error
            # Option 1: Skip and continue
            # print(f"Warning: Skipping {file} - {str(e)}")
            # continue
            
            # Option 2: Raise error
            raise Exception(f"Error processing {file}: {str(e)}")
    
    # Merge all tables
    if not all_tables:
        raise ValueError("No data was extracted from any file")
    
    merged_df = pd.concat(all_tables, ignore_index=True, sort=False)
    
    return merged_df

def save_merged_data(folder_path="XLS", output_file="merged_tables.csv"):
    """
    Convenience function to merge and save in one call.
    """
    try:
        df = merge_xls_files(folder_path, output_file)
        df.to_csv(output_file, index=False, encoding='utf-8')
        return True, f"Successfully saved {len(df)} rows to {output_file}", df
    except Exception as e:
        return False, str(e), None

# Execute when script is run directly
if __name__ == "__main__":
    # Default values when running directly
    FOLDER = "XLS"
    OUTPUT = "merged_tables.csv"
    
    try:
        df = merge_xls_files(FOLDER, OUTPUT)
        df.to_csv(OUTPUT, index=False, encoding='utf-8')
        
        # Prints only when running directly
        print("✅ PROCESS COMPLETED SUCCESSFULLY")
        print("=" * 50)
        print(f"📁 Source folder: {FOLDER}")
        print(f"💾 Output file: {OUTPUT}")
        print(f"📊 Total rows: {len(df)}")
        print(f"📋 Total columns: {len(df.columns)}")
        
    except Exception as e:
        print(f"❌ Error: {e}")