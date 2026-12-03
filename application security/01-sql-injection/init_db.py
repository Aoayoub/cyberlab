import sqlite3

# Connexion à la base de données
connection = sqlite3.connect("database.db")

# Création d'un curseur pour exécuter les requêtes SQL
cursor = connection.cursor()

# Création de la table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

# Ajout des utilisateurs fictifs
cursor.execute(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    ("admin", "admin123")
)

cursor.execute(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    ("ayoub", "test123")
)

connection.commit()
connection.close()

print("Database initialized successfully!")
