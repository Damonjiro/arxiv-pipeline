import os
import re
import pandas as pd
import datetime

date_pattern = r'\d{1,2}\s\w{3}\s\d{4}'
today = datetime.date.today()

def extract_last_date(text):
    """Finds all dates in a string and returns the last one, or None if none found."""
    # re.findall finds all non-overlapping matches of the pattern
    all_dates = re.findall(date_pattern, text)
    
    if all_dates:
        # Return the last item in the list of dates
        return all_dates[-1]
    else:
        return None

def clean_arxiv_data(data, path):
    """Clean raw ArXiv scraped data."""
    df = pd.DataFrame(data)
    
    # Remove prefixes
    df['paper_id'] = df['paper_id'].str.replace('arXiv:', '', regex=False).str.strip()
    df['title'] = df['title'].str.replace('Title:', '', regex=False).str.strip()
    
    df['author'] = df['author'].astype(str).str.replace(r'[\[\]]', '', regex=True).str.strip()
    
    df['submission_date'] = df['submission_date'].apply(extract_last_date)
    
    split_parts = df['primary_subject'].str.rsplit('(', n=1)

    df['subject'] = split_parts.str[0].str.strip()

    df['subject_code'] = split_parts.str[1].str.strip(')')

    columns = ['paper_id', 'title', 'abstract', 'author', 'submission_date', 'subject', 'subject_code']
    cleaned_df = df[columns]

    os.makedirs(path, exist_ok=True)  # 👈 make sure staging dir exists
    out_file = os.path.join(path, f"arxiv_{today}.parquet")
    cleaned_df.to_parquet(out_file, compression="snappy")
    print(f"cleaned data has been saved as {out_file}")