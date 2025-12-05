import pymysql

class DBUtils:
    def __init__(self):
        # 实际项目中，这些配置应该从 config.yaml 读取
        self.host = "127.0.0.1"
        self.user = "root"
        self.password = "123456"
        self.database = "ecommerce_db"
        self.charset = "utf8"
        self.conn = None
        self.cursor = None

    def connect(self):
        """建立连接"""
        try:
            self.conn = pymysql.connect(
                host=self.host, user=self.user, password=self.password,
                database=self.database, charset=self.charset
            )
            self.cursor = self.conn.cursor()
        except Exception as e:
            print(f"数据库连接失败: {e}")

    def query_one(self, sql):
        """查询一条数据"""
        self.connect()
        try:
            self.cursor.execute(sql)
            result = self.cursor.fetchone() # 拿到查询结果
            return result
        except Exception as e:
            print(f"查询失败: {e}")
            return None
        finally:
            self.close() # 查完记得关门

    def close(self):
        """关闭连接"""
        if self.cursor: self.cursor.close()
        if self.conn: self.conn.close()

# 调试用
if __name__ == '__main__':
    db = DBUtils()
    res = db.query_one("SELECT count(*) FROM users")
    print(res)