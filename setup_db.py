import sqlite3

db_address = "/home/niger/tg_bot/stalin.db"

def create_db():
    con = sqlite3.connect(db_address)
    cur = con.cursor()

    cur.execute('CREATE TABLE votes(user_id, book, score)')
    con.commit()
    con.close()
    
def create_users_table():
    con = sqlite3.connect(db_address)
    cur = con.cursor()

    cur.execute('CREATE TABLE users(id, role, tg_id)')
    con.commit()
    con.close()
    

if __name__ == '__main__':
    con = sqlite3.connect(db_address)
    cur = con.cursor()
    
    # cur.execute("ALTER TABLE achievements ADD COLUMN giver_id")
    # # nigers = cur.execute('SELECT rowid from achievements').fetchall()
    # # print(nigers)
    # # cur.execute('DELETE FROM achievements WHERE rowid=3')
    # # n = len(nigers)
    # # for i in range(n):
    
    # # cur.execute("UPDATE achievements SET ADD COLUMN tg_id")
    cur.execute("UPDATE achievements SET giver_id=?", ('465645962',))
    
    con.commit()
    con.close()
    # create_users_table()
