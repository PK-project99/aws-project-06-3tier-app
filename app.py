from flask import Flask
import pymysql

app = Flask(__name__)

@app.route('/')
def hello():
    try:
        conn = pymysql.connect(
            host='p6-mysql-db.cbqq6mqe6v31.ap-south-1.rds.amazonaws.com',
            user='admin',
            password='<YOUR_RDS_PASSWORD>',
            database='mysql'
        )
        cursor = conn.cursor()
        cursor.execute('SELECT VERSION()')
        version = cursor.fetchone()[0]
        conn.close()
        return f'''<h1>P6 Three-Tier App</h1>
<p>EC2 ✓ | RDS ✓</p>
<p>Database version: {version}</p>'''
    except Exception as e:
        return f'<h1>Error</h1><p>{str(e)}</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)