from flask import Flask, url_for, request
from flask import session, redirect
import secrets 

app = Flask(__name__)
# Set the secret key to some random bytes. Keep this really secret!
app.secret_key = secrets.token_hex()
print(f"Chave secreta : {app.secret_key}")

@app.route('/')
def index():
    if 'username' in session:
        return f'Logged in as {session["username"]}'
    return 'You are not logged in'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        session['username'] = request.form['username']
        session['senha'] = request.form['senha']
        return redirect(url_for('index'))
    
    return '''
        <form method="post">
            <p><input placeholder=username type=text name=username>
            <p><input placeholder=senha type=text name=senha>
            <p><input type=submit value=Login>
        </form>
    '''

@app.route('/logout')
def logout():
    # remove the username from the session if it's there
    session.pop('username', None)
    return redirect(url_for('index'))

@app.route("/cadastro/<usuario>/<int:idade>")
def hello_world(usuario, idade):
    return {
        "Usuario": usuario,
        "Idade": idade,
    }

@app.route('/login', methods=['GET', 'POST'])
def loginteste():
    if request.method == 'GET':
        return 'This is a GET method'
    else:
        return 'This is a POST method'

@app.route('/user/<username>')
def profile(username):
    return f'{username}\'s profile'

with app.test_request_context():
    print(url_for('index'))
    print(url_for('login'))
    print(url_for('hello_world', usuario='Vinicius', idade=21))