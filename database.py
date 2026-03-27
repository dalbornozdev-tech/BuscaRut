import mssql_python as mssql

class SqlServerDomain:
    def __init__(self, server, database):
        self.server = server
        self.database = database
        self.connection = None

    def connect(self):
        try:
            self.connection = mssql.connect(
                f"Server={self.server};"
                f"Database={self.database};"
                "Trusted_Connection=Yes;"
                "TrustServerCertificate=Yes;"
            )
        except mssql.Error as ex:
            raise RuntimeError(f"Connection failed: {ex}")

    def disconnect(self):
        if self.connection:
            self.connection.close()
            self.connection = None

    def execute_query(self, sql, params=None):
        if not self.connection:
            raise RuntimeError("No database connection")

        cursor = self.connection.cursor()
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)

        return cursor.fetchall()
    
