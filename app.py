from flask import Flask, render_template, request
import mysql.connector
from mysql.connector import Error

db_config = {
    'host': 'localhost',
    'database': 'restro',
    'user': 'root',
    'password': 'India@12345'
}

def get_db_connection():
    try:
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

app = Flask(__name__)

@app.route('/')
def sign_up():
    return render_template('index.html')


@app.route('/signup', methods=['POST'])
def signup():
    name = request.form['name']
    password = request.form['password']
    table_number = request.form['table_number']
    
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute("INSERT INTO menu (name, password, table_number) VALUES (%s, %s, %s)", 
                           (name, password, table_number))
            connection.commit()
            return render_template('homepage.html')
        except Error as e:
            return f"Error: {e}"
        finally:
            cursor.close()
            connection.close()
    else:
        return "Failed to connect to the database."


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/order')
def order():
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM menu1")   # Ensure this table exists
            items = cursor.fetchall()
            return render_template('order.html', items=items)
        except Error as e:
            return f"Error: {e}"
        finally:
            cursor.close()
            connection.close()
    else:
        return "Failed to connect to the database."


@app.route('/menu')
def menu():
    return render_template('menu.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/review')
def review():
    return render_template('review.html')


@app.route('/homepage')
def homepage():
    return render_template('homepage.html')


@app.route('/orderc')
def orderc():
    return render_template('orderc.html')


if __name__ == '__main__':
    app.run(debug=True)
