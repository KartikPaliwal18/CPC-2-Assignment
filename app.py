from flask import Flask, request, render_template, redirect
import requests

app = Flask(__name__)

@app.route('/', methods = ['POST', 'GET'])
def home():
    if request.method == "POST":
        #api request
        url = "https://api.quotable.io/random"
        
        response = requests.get(url, verify = False)
        quote = response.json()
        
        # print(quote['content'])
        
        return render_template('index.html', quote = quote)

    return render_template('index.html')    


if __name__ == "__main__":
    app.run(host = '0.0.0.0', port = 5001)