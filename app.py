from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shubham@8030",
    database="registration_db"
)

cursor = db.cursor()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/register', methods=['POST'])
def register():

    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    confirm = request.form['confirmpassword']

    if password != confirm:
        return "Passwords do not match"

    sql = """
    INSERT INTO users(username,email,password)
    VALUES(%s,%s,%s)
    """

    values = (username, email, password)

    cursor.execute(sql, values)
    db.commit()

    return "Registration Successful!"


if __name__ == '__main__':
    app.run(debug=True)