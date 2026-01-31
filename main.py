import httplib2
from bs4 import BeautifulSoup, SoupStrainer


def collect_pages(page_name):
    http = httplib2.Http()
    status, response = http.request(f'https://en.wikipedia.org/{page_name}')

    internal = set()
    for link in BeautifulSoup(response, 'html.parser', parse_only=SoupStrainer('a')):
        if link.has_attr('href') and link['href'].startswith("/wiki/") and ':' not in link['href']:
            internal.add(link['href'])

    for to_remove in ['/wiki/Main_Page', page_name]:
        internal.discard(to_remove)
    return internal


internal = collect_pages("wiki/Ilham_Ahmed")
for link in internal:
    print(collect_pages(link))
