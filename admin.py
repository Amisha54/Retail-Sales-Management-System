
import hashlib
from core.db_connection import get_connection


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def create_admin_table():
    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            admin_id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL
        )
    """)

    connection.commit()
    cursor.close()
    connection.close()


def create_default_admin(username, password):
    connection = get_connection()

    if connection is None:
        return False

    cursor = connection.cursor()

    hashed_password = hash_password(password)

    cursor.execute(
        "INSERT IGNORE INTO admin (username, password_hash) VALUES (%s, %s)",
        (username, hashed_password)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return True


def verify_admin(username, password):
    connection = get_connection()

    if connection is None:
        return False

    cursor = connection.cursor()

    hashed_password = hash_password(password)

    cursor.execute(
        "SELECT * FROM admin WHERE username = %s AND password_hash = %s",
        (username, hashed_password)
    )

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    return result is not None

if __name__ == "__main__":
    create_admin_table()

    create_default_admin("admin", "Admin@1234")

    print("Admin Account Created Successfully!")
    print("Username: admin")
    print("Password: Admin@1234")