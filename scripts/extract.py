from bs4 import BeautifulSoup
import requests
import json
import datetime
import os

today = datetime.date.today()

def extract_paper_ids(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    dt_tags = soup.find_all('dt')

    extracted_ids = []

    for dt_tag in dt_tags:
        a_tag = dt_tag.find('a', title='Abstract')
        a_href = a_tag.get('href')
        extracted_ids.append(a_href)
    return extracted_ids

def get_paper_urls(page_url):
    try:
        response = requests.get(page_url)
        if response.status_code == 200:
            extract_paper_ids(response.content)

            paper_urls = []

            for ids in extract_paper_ids(response.content):
                paper_urls.append('https://arxiv.org' + ids)
            return paper_urls
        
        else:
            print(f"Failed to retrieve HTML content. Status code: {response.status_code}")
            return None

    except Exception as e:
            print(f"An error occurred: {e}")
            return None
    
def extract_contents(url, path):
    paper_id, title, abstract, author, submission_date, primary_subject = [], [], [], [], [], []

    os.makedirs(path, exist_ok=True)
    out_file = os.path.join(path, f"arxiv_{today}.json")

    for paper_url in get_paper_urls(url):

        response = requests.get(paper_url)
        soup = BeautifulSoup(response.content, 'html.parser')

        # Getting paper ids
        id_container = soup.find('span', class_='arxivid')
        id_a_tag = id_container.find('a')
        id = id_a_tag.get_text()
        paper_id.append(id)

        # Getting the titles
        title_container = soup.find('h1', class_='title mathjax')
        paper_title = title_container.get_text()
        title.append(paper_title)

        # Getting the abstract
        paper_abstract = soup.find('div', id='content-inner')
        summary = paper_abstract.find('blockquote')
        summary_no_span = ''.join(summary.find_all(string=True, recursive=False)).strip()
        abstract.append(summary_no_span)

        # Getting the authors
        author_container = soup.find('div', class_='authors')
        a_tags = author_container.find_all('a')  
        authors_name_list = []

        for a_tag in a_tags:
                name = a_tag.get_text()
                authors_name_list.append(name)
        author.append(authors_name_list)

        # Getting the submission date
        date = soup.find('div', class_='dateline').get_text()
        submission_date.append(date)

        # Getting the primary subject
        subject = soup.find('span', class_='primary-subject').get_text()
        primary_subject.append(subject)


    data = [
            {
                "paper_id": pid,
                "title": t,
                "abstract": abs_,
                "author": a,
                "submission_date": sd,
                "primary_subject": subj
            }
            for pid, t, abs_, a, sd, subj in zip(
                paper_id, title, abstract, author, submission_date, primary_subject
            )
        ]

    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"raw data has been saved as {out_file}")

    return data