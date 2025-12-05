import sqlite3

def init_db(path='resultados.db'):
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS resultados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            a REAL, b REAL, F REAL, c REAL, Qmax REAL,
            Q_otima REAL, P_otimo REAL, lucro REAL, timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print('Banco inicializado em', path)

if __name__ == '__main__':
    init_db()
