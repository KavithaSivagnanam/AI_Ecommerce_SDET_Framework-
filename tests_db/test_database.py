from utils.db_helper import DatabaseHelper


def test_create_users_table():

    db = DatabaseHelper()

    db.create_table()

    connection = db.connect()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='users'"
    )

    result = cursor.fetchone()

    assert result is not None
    assert result[0] == "users"

    connection.close()


def test_insert_user():

    db = DatabaseHelper()

    db.create_table()
    db.insert_user("kavitha", "kavitha@gmail.com")

    connection = db.connect()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        ("kavitha",)
    )

    result = cursor.fetchone()

    assert result is not None
    assert result[1] == "kavitha"
    assert result[2] == "kavitha@gmail.com"

    connection.close()


def test_update_user():

    db = DatabaseHelper()

    db.create_table()
    db.insert_user("update_test", "old@gmail.com")
    db.update_user("update_test", "new@gmail.com")

    connection = db.connect()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT email FROM users WHERE username = ?",
        ("update_test",)
    )

    result = cursor.fetchone()

    assert result is not None
    assert result[0] == "new@gmail.com"

    connection.close()


def test_delete_user():

    db = DatabaseHelper()

    db.create_table()
    db.insert_user("delete_test", "delete@gmail.com")
    db.delete_user("delete_test")

    connection = db.connect()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        ("delete_test",)
    )

    result = cursor.fetchone()

    assert result is None

    connection.close()