import pytest
from unittest.mock import MagicMock, patch
from database.database import Database


@pytest.fixture(autouse=True)
def reset_singleton():
    Database._instances = {}  # сброс кеша Singleton

@pytest.fixture
def mock_db(monkeypatch):
    # Мокаем psycopg.connect
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conn.cursor.return_value = mock_cursor

    monkeypatch.setattr("psycopg.connect", lambda **kwargs: mock_conn)

    db = Database()
    return db, mock_conn, mock_cursor

def test_connect_disconnect(monkeypatch):
    mock_conn = MagicMock()
    monkeypatch.setattr("psycopg.connect", lambda **kwargs: mock_conn)
    db = Database()
    
    # connect возвращает замоканный объект
    conn = db.connect()
    assert conn == mock_conn

    # disconnect вызывает close у курсора и соединения
    db.disconnect()
    db.cur.close.assert_called_once()
    db.conn.close.assert_called_once()

def test_connect_exception(monkeypatch):
    # Подменяем psycopg.connect, чтобы он выбрасывал исключение
    monkeypatch.setattr("psycopg.connect", lambda **kwargs: (_ for _ in ()).throw(Exception("Connection failed")))

    with pytest.raises(Exception) as exc_info:
        Database()

    assert "Connection failed" in str(exc_info.value)

def test_insert(mock_db):
    db, _, cur = mock_db
    cur.fetchone.return_value = [123]  # id, который вернёт RETURNING id

    data = {"name": "Alice", "age": 30}
    fk = {"resume_id": 10}

    inserted_id = db.insert("applicant", data, **fk)

    # Проверка, что вернулся id
    assert inserted_id == 123

    # Проверка, что execute вызван с правильным SQL и значениями
    expected_columns = "name,age,resume_id"
    expected_placeholders = "%s,%s,%s"
    expected_values = ("Alice", 30, 10)
    cur.execute.assert_called_once()
    sql_executed = cur.execute.call_args[0][0]
    values_passed = cur.execute.call_args[0][1]
    assert expected_columns in sql_executed
    assert expected_placeholders in sql_executed
    assert values_passed == expected_values

def test_insert_exception(mock_db):
    db, _, cur = mock_db
    # Подменяем execute, чтобы выбрасывал исключение
    cur.execute.side_effect = Exception("Insert failed")

    data = {"name": "Alice"}

    with pytest.raises(Exception) as exc_info:
        db.insert("applicant", data)

    assert "Insert failed" in str(exc_info.value)

def test_get_reference_id_found(mock_db):
    db, _, cur = mock_db
    cur.fetchone.return_value = [42]

    instance = {"name": "Python"}
    result = db.get_reference_id("skill", "name", instance, "name")
    assert result == 42
    cur.execute.assert_called_once()

def test_get_reference_id_not_found(mock_db):
    db, _, cur = mock_db
    cur.fetchone.return_value = None

    instance = {"name": "Python"}
    result = db.get_reference_id("skill", "name", instance, "name")
    assert result is None

