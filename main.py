import httplib2
from bs4 import BeautifulSoup, SoupStrainer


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


def links_for_depth(article, depth):
    final_links = set()
    temp_links = [article]
    for current in range(depth+1):
        temp_links = collect_internal_links(temp_links)
        redundant = final_links.intersection(temp_links)
        temp_links = temp_links - redundant
        final_links.update(temp_links)
    return final_links


final_links = links_for_depth("wiki/Ilham_Ahmed", 2)
