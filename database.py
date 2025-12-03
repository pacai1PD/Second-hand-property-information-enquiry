import sqlite3
from typing import List, Dict

class Database:
    def __init__(self, db_name: str = 'houses.db'):
        try:
            self.conn = sqlite3.connect(db_name)
            self.create_table()
        except sqlite3.Error as e:
            print(f"无法连接到数据库: {e}")
            self.conn = None

    def create_table(self):
        global cursor
        if self.conn:
            try:
                cursor = self.conn.cursor()
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS houses (
                        tital INTEGER PRIMARY KEY AUTOINCREMENT,
                        city TEXT,
                        location TEXT,
                        house_info TEXT,
                        total_price REAL,
                        unit_price REAL
                    )
                ''')
                self.conn.commit()
            except sqlite3.Error as e:
                print(f"无法创建表: {e}")
            finally:
                cursor.close()  # 确保游标被关闭

    def store_house_info(self, house_info1: List[Dict[str, any]]):
        if self.conn:
            try:
                cursor = self.conn.cursor()
                cursor.executemany('''
                   INSERT INTO houses (city, location, house_info, total_price, unit_price)
                   VALUES (?, ?, ?, ?, ?)
                   ''', [(
                            house['city'],
                            house['location'],
                            house['house_info'],
                            house['total_price'].replace('万', ''),
                            house['unit_price'],
                        ) for house in house_info1])
                self.conn.commit()
            except sqlite3.Error as e:
                print(f"无法存储房屋信息: {e}")
            finally:
                cursor.close()  # 确保游标被关闭

    def query_houses(self, city: str, location: str = '', house_info: str = ''):
        if self.conn:
            query = "SELECT * FROM houses WHERE city=?"
            params = [city]
            if location:
                query += " AND location LIKE ?"
                params.append(f"%{location}%")
            if house_info:
                query += " AND house_info LIKE ?"
                params.append(f"%{house_info}%")

            cursor = self.conn.cursor()
            try:
                cursor.execute(query, params)
                return cursor.fetchall()
            finally:
                cursor.close()  # 确保游标被关闭

    def close(self):
        try:
            if self.conn:
                self.conn.close()
                self.conn = None
        except sqlite3.Error as e:
            print(f"无法断开数据库连接: {e}")