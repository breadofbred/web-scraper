#Oakly Herrington
#Final Assignment
#12.15.2026

#scrapes target website then generates a report |
#1) unique URLs of all pages found
#2) unique image URLs found
#3) phone numbers found
#4) all page text content (stored in one string variable)
#5) zip codes found
#6) unique vocabulary (NLTK)
#7) possible verbs (NLTK)
#8) possible nouns (NLTK)

from __future__ import print_function

#python standard libraries
import re                           #regular expressions for phone numbers and zip codes

#python 3rd Party Libraries
import requests                     #retrieve web pages
from bs4 import BeautifulSoup       #parse the HTML of each page
import nltk                         #natural language processing of the text

SEED_URL = 'https://books.toscrape.com/'     #the site to scrape

#regex patterns provided with the assignment
zipPatt = re.compile(b'\d{5}(?:-\d{4})?')                       #zip code regex
phonePatt = re.compile(b'\(?\d{3}\)?-? *\d{3}-? *-?\d{4}')      #phone number regex

#parts of speech from the class tagger example
verbTags = ['VB', 'VBD', 'VBG', 'VBN', 'VBP', 'VBZ']
nounTags = ['NN', 'NNS', 'NNP', 'NNPS']


def makeFullURL(pageURL, link):
    #same idea as the class image example: if the link does not start
    #with 'http' it is relative, so build the full URL ourselves.
    if link[0:4] == 'http':
        return link

    if link[0:1] == '/':                            #starts at the top of the site
        return SEED_URL + link[1:]

    folder = pageURL[0:pageURL.rfind('/') + 1]      #folder the current page is in
    while link[0:3] == '../':                       #each ../ means go up one folder
        link = link[3:]
        folder = folder[0:folder[0:-1].rfind('/') + 1]

    return folder + link


def crawlSite():
    toVisit = [SEED_URL]        #pages waiting to be visited
    pageURLs = set()            #unique page URLs found
    imageURLs = set()           #unique image URLs found
    allText = ''                #all of the text from every page

    while len(toVisit) > 0:
        url = toVisit.pop(0)
        if url in pageURLs:                     #already visited this page
            continue

        try:
            page = requests.get(url)                            #retrieve the page
            soup = BeautifulSoup(page.content, 'html.parser')   #convert the page into soup
        except Exception as err:
            print(url, err)
            continue

        pageURLs.add(url)
        print('Scanned:', url)

        #find the image tags
        images = soup.findAll('img')
        for eachImage in images:
            try:
                imgURL = eachImage['src']
                imageURLs.add(makeFullURL(url, imgURL))
            except Exception as err:
                continue

        #find the links, and only follow the ones inside the site
        links = soup.findAll('a')
        for eachLink in links:
            try:
                linkURL = makeFullURL(url, eachLink['href'])
                if linkURL[0:len(SEED_URL)] == SEED_URL:
                    if linkURL not in pageURLs:
                        toVisit.append(linkURL)
            except Exception as err:
                continue

        #add this page's text to the string variable
        allText = allText + ' ' + soup.get_text(' ', strip=True)

    return pageURLs, imageURLs, allText


def processText(allText):
    tokens = nltk.word_tokenize(allText)        #extract the tokens (basically words)
    TextCorpus = nltk.Text(tokens)              #build a text corpus

    #unique vocabulary, the same way as the class NLTK solution
    vocabulary = set(TextCorpus)

    #tag each word with its part of speech, then pull out verbs and nouns
    verbs = set()
    nouns = set()
    tags = nltk.pos_tag(tokens)
    for eachTag in tags:
        word = eachTag[0]
        pos = eachTag[1]
        if pos in verbTags:
            verbs.add(word)
        elif pos in nounTags:
            nouns.add(word)

    return vocabulary, verbs, nouns


def printList(title, items):
    print()
    print('=' * 60)
    print(title, '(' + str(len(items)) + ' found)')
    print('=' * 60)
    count = 1
    for item in sorted(items):
        print(str(count) + '. ' + item)
        count = count + 1


def main():
    print('Scraping:', SEED_URL)
    pageURLs, imageURLs, allText = crawlSite()

    #1) and 2) pages and images
    printList('1) UNIQUE PAGE URLs', pageURLs)
    printList('2) UNIQUE IMAGE URLs', imageURLs)

    #the provided regex patterns are bytes, so search the text as bytes
    textBytes = allText.encode()

    #3) phone numbers
    phones = set()
    for eachPhone in phonePatt.findall(textBytes):
        phones.add(eachPhone.decode())
    printList('3) PHONE NUMBERS', phones)

    #4) all of the text is stored in the string variable allText
    print()
    print('=' * 60)
    print('4) TEXT CONTENT (stored in the string variable allText)')
    print('=' * 60)
    print('Total characters of text collected:', len(allText))
    print('First 500 characters:')
    print(allText[0:500])

    #5) zip codes
    zips = set()
    for eachZip in zipPatt.findall(textBytes):
        zips.add(eachZip.decode())
    printList('5) ZIP CODES', zips)

    #6), 7) and 8) NLTK
    vocabulary, verbs, nouns = processText(allText)
    printList('6) UNIQUE VOCABULARY', vocabulary)
    printList('7) POSSIBLE VERBS', verbs)
    printList('8) POSSIBLE NOUNS', nouns)

    print()
    print('Script Complete')


if __name__ == '__main__':
    main()
