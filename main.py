import httplib2
from bs4 import BeautifulSoup, SoupStrainer
from collections import defaultdict
import string

def collect_internal_links(page_name_list):
    collected_links = set()
    for page_name in page_name_list:
        http = httplib2.Http()
        status, response = http.request(f'https://en.wikipedia.org/{page_name}')

        internal = set()
        for link in BeautifulSoup(response, 'html.parser', parse_only=SoupStrainer('a')):
            if link.has_attr('href') and link['href'].startswith("/wiki/") and ':' not in link['href']:
                internal.add(link['href'])

        for to_remove in ['/wiki/Main_Page', page_name]:
            internal.discard(to_remove)
        collected_links.update(internal)
    return collected_links

def get_word_frequency(page_name_list):
    word_frequency_dict = defaultdict(int)
    for page_name in page_name_list:
        page_content = ''
        http = httplib2.Http()
        status, response = http.request(f'https://en.wikipedia.org/{page_name}')

        # paragraps sometimes does not contain all the words content of a wiki page
        # but did not find one which is not extemly complex way to get the content
        for parag in BeautifulSoup(response, 'html.parser').find_all('p'):
            page_content += parag.get_text()
        for word in page_content.split():
            if word.strip(string.punctuation).isalpha():
                word_frequency_dict[word.lower().strip(string.punctuation)] +=1

    return word_frequency_dict


def links_for_depth(article, depth):
    final_links = set()
    temp_links = [article]
    for current in range(depth):
        temp_links = collect_internal_links(temp_links)
        redundant = final_links.intersection(temp_links)
        temp_links = temp_links - redundant
        final_links.update(temp_links)
    return final_links


final_links = links_for_depth("wiki/Ilham_Ahmed", 1)
dict = get_word_frequency(final_links)