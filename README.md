# Assessment

A Python application that takes an article and a depth parameter as input, and generates a word-frequency dictionary by traversing Wikipedia articles up to the specified depth.

## Dependencies

* python 3.12
* flask
* httplib2
* beautifulsoup4

## Executing program

* First start the server application by running:
```
flask run
```
* Then the application get and post method can be accessed to generates the expected word-frequency dictionary.

### Endpoint
POST /keywords
example:
```
curl --header "Content-Type: application/json" --request POST --data '{"article":"Ilham_Ahmed","depth":"1","ignore_list": ["is"], "percentile": "1"}' http://localhost:5000/keywords
```

RESPONSE
```json
{
	"word": ("number_of_word_occurences", "percentage_frequency"),
    ...
}
```

GET /wordfrequency
example:
```
http://localhost:5000/wordfrequency?depth=1&article=Ilham_Ahmed
```

RESPONSE
```json
{
	"word": ("number_of_word_occurences", "percentage_frequency"),
    ...
}
```