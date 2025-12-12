from flask import g, current_app
import mysql.connector

def get_db():
    if 'db' not in g:
        g.db = mysql.connector.connect(
            host=current_app.config['DB_HOST'],
            database=current_app.config['DB_DATABASE'],
            user=current_app.config['DB_USER'],
            password=current_app.config['DB_PASSWORD']
        )
        g.db.autocommit = True
    
    return (g.db, g.db.cursor(dictionary=True, buffered=True))
