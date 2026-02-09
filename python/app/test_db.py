import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=pothole-server.database.windows.net;"
    "DATABASE=pothole_geotag;"
    "UID=pothole-server;"
    "PWD=Bhuvanraj@123;"
    "Encrypt=yes;"
    "TrustServerCertificate=no;"
    "Connection Timeout=30;"
)

print("✅ Connected to Azure SQL successfully!")
conn.close()

