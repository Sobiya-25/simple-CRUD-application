from flask import Flask, request

app = Flask(__name__)

data = []

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        item = request.form['item']
        data.append(item)

    output = "<h1>To-Do List</h1>"
    for d in data:
        output += f"<p>{d}</p>"

    output += '''
        <form method="post">
            <input name="item">
            <button>Add</button>
        </form>
    '''

    return output

app.run(debug=True)