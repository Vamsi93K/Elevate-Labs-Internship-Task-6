from flask import Flask, render_template, request, redirect, url_for
from data_store import load_messages, save_message

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        save_message(name, email, message)
        return redirect(url_for('contact'))
    submissions = load_messages()
    return render_template('contact.html', submissions=submissions)

if __name__ == '__main__':
    app.run(debug=True)