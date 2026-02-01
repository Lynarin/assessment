import httplib2
from bs4 import BeautifulSoup, SoupStrainer
from collections import defaultdict
import string


def collect_internal_links(page_name_list: list) -> set:
    collected_links = set()
    for page_name in page_name_list:
        http = httplib2.Http()
        status, response = http.request(f'https://en.wikipedia.org/wiki/{page_name}')

        internal = set()
        for link in BeautifulSoup(response, 'html.parser', parse_only=SoupStrainer('a')):
            if link.has_attr('href') and link['href'].startswith("/wiki/") and ':' not in link['href']:
                internal.add(link['href'])

        for to_remove in ['/wiki/Main_Page', page_name]:
            internal.discard(to_remove)
        collected_links.update(internal)
    return collected_links


def get_word_frequency(page_name_list: set, ignore_list: list = [], percentile: int = 0) -> dict:
    word_occurence_dict = defaultdict(int)
    for page_name in page_name_list:
        page_content = ''
        http = httplib2.Http()
        status, response = http.request(f'https://en.wikipedia.org/{page_name}')

        # paragraps sometimes does not contain all the word content of a wiki page
        # but did not find another way which is not extemly complex to get the content
        for parag in BeautifulSoup(response, 'html.parser').find_all('p'):
            page_content += parag.get_text()
        for word in page_content.split():
            if word.strip(string.punctuation).isalpha() and word not in ignore_list:
                word_occurence_dict[word.lower().strip(string.punctuation)] +=1

    word_count = sum(word_occurence_dict.values())
    word_frequency_dict = {}
    for k, v in word_occurence_dict.items():
        word_percentile = round(v/word_count*100, 2)
        if word_percentile > percentile:
            word_frequency_dict[k] = (v, word_percentile)
    return word_frequency_dict


def links_for_depth(article: str, depth: int) -> set:
    final_links = set()
    temp_links = [article]
    for current in range(depth):
        temp_links = collect_internal_links(temp_links)
        redundant = final_links.intersection(temp_links)
        temp_links = temp_links - redundant
        final_links.update(temp_links)
    return final_links
