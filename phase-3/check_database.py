from database import init_db, DATABASE_PATH

init_db()

print("Database created successfully!")
print("Database location:", DATABASE_PATH)