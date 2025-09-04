import os
import pandas as pd
import re

def clean_cve_csv_files(folder_path):
    # Create the 'cleaned' subfolder if it doesn't exist
    cleaned_folder = os.path.join(folder_path, 'cleaned')
    os.makedirs(cleaned_folder, exist_ok=True)

    # List all CSV files in the folder
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.csv'):
            file_path = os.path.join(folder_path, filename)
            df = pd.read_csv(file_path)

            # Rename CVSSv2 to CVSS
            if 'CVSSv2' in df.columns:
                df.rename(columns={'CVSSv2': 'CVSS'}, inplace=True)

            # Remove unnecessary columns
            columns_to_remove = [
                'CVSSv3', 'Instances', 'Exceptions', 'First Found Date',
                'Malware', 'Exploits', 'Reintroduced'
            ]
            df.drop(columns=[col for col in columns_to_remove if col in df.columns], inplace=True)

            # Remove duplicates based on Title
            if 'Title' in df.columns:
                df.drop_duplicates(subset='Title', inplace=True)

            # Extract CVE ID from Title
            def extract_cve(title):
                match = re.search(r'CVE-\\d{4}-\\d{4,7}', str(title))
                return match.group(0) if match else None

            df['CVE ID'] = df['Title'].apply(extract_cve)

            # Remove rows without CVE ID
            df = df[df['CVE ID'].notna()]

            # Add Hostname and IP Address columns
            df['Hostname'] = ''
            df['IP Address'] = ''

            # Reorder columns
            desired_order = ['Title', 'CVE ID', 'Hostname', 'IP Address', 'CVSS']
            existing_columns = [col for col in desired_order if col in df.columns]
            remaining_columns = [col for col in df.columns if col not in existing_columns]
            df = df[existing_columns + remaining_columns]

            # Save cleaned file
            cleaned_file_path = os.path.join(cleaned_folder, f'Cleaned_{filename}')
            df.to_csv(cleaned_file_path, index=False)

# Run the cleaning function on your folder
clean_cve_csv_files(r'C:\Temp\wok\VAPT\Vulnerability Listing')
