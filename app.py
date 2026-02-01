
from flask import Flask, request, jsonify
from main import get_word_frequency, links_for_depth

app = Flask(__name__)


@app.route('/wordfrequency', methods=['GET'])
def handle_get():
    if request.method == 'GET':
        article = str(request.args['article'])
        depth = int(request.args['depth'])
        wiki_links = links_for_depth(article, depth)
        word_frequency = get_word_frequency(wiki_links)
        return jsonify(word_frequency)


@app.route('/keywords', methods=['POST'])
def handle_post():
    if request.method == 'POST':
        if data := request.get_json():
            article = str(data['article'])
            depth = int(data['depth'])
            ignore_list = data['ignore_list']
            percentile = int(data['percentile'])
            wiki_links = links_for_depth(article, depth)
            word_frequency = get_word_frequency(wiki_links, ignore_list=ignore_list, percentile=percentile)
            return jsonify(word_frequency)


if __name__ == '__main__':
    app.run()
