# Web scraper

A Python script that crawls a whole website, collects its pages and images, and sorts every word it finds. Written as the final project for a Python scripting course. The target is [Books to Scrape](https://books.toscrape.com/), a made-up bookstore that exists for scraping practice.

Write-up: https://oaklyherrington.wahoo-bonytongue.ts.net/projects/web-scraper.html

## What it reports

| Item | Found |
| --- | --- |
| Unique page addresses | 1,195 |
| Unique image addresses | 2,000 |
| Phone number matches | 30 |
| Zip code matches | 519 |
| Unique vocabulary (NLTK) | 26,879 |
| Possible verbs | 6,200 |
| Possible nouns | 17,995 |

The full run is in [sample-output.pdf](sample-output.pdf) (733 pages).

## Run it

```
pip install -r requirements.txt
python -m nltk.downloader punkt punkt_tab averaged_perceptron_tagger averaged_perceptron_tagger_eng
python web_scraper.py
```

It visits more than a thousand pages, so it takes a while.

## Known limits

- **False matches.** None of the 30 phone numbers are real, and at most one of the 519 zip codes could be. Nearly all are digits from inside the books' product codes. The regex patterns came with the assignment and do not check what surrounds a match.
- **Repeat addresses.** The home page is counted twice, as `/` and `/index.html`.
- **Vocabulary includes everything NLTK calls a token**, so punctuation, prices and product codes count.
