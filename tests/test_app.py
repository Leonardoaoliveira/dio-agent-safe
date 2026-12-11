from contextlib import closing
import sqlite3
import tempfile
import unittest
from pathlib import Path

from agent.app import (
    fazer_login,
    gerar_hash_senha,
    migrar_senhas_legadas,
    verificar_senha,
)


class PasswordAuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "banco_de_dados.db"
        with closing(sqlite3.connect(self.database_path)) as connection, connection:
            connection.execute(
                "CREATE TABLE usuarios (username TEXT, password TEXT)"
            )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_password_hash_is_salted_and_verified(self):
        password = "segredo-de-teste"
        first_hash = gerar_hash_senha(password)
        second_hash = gerar_hash_senha(password)

        self.assertNotEqual(first_hash, second_hash)
        self.assertNotIn(password, first_hash)
        self.assertTrue(verificar_senha(password, first_hash))
        self.assertFalse(verificar_senha("senha-incorreta", first_hash))

    def test_login_verifies_hash_and_rejects_plaintext_storage(self):
        password_hash = gerar_hash_senha("senha-correta")
        with closing(sqlite3.connect(self.database_path)) as connection, connection:
            connection.executemany(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                [("alice", password_hash), ("legacy", "senha-antiga")],
            )

        self.assertEqual(
            fazer_login("alice", "senha-correta", self.database_path),
            "Acesso Permitido!",
        )
        self.assertEqual(
            fazer_login("alice", "senha-incorreta", self.database_path),
            "Acesso Negado.",
        )
        self.assertEqual(
            fazer_login("legacy", "senha-antiga", self.database_path),
            "Acesso Negado.",
        )

    def test_migration_hashes_legacy_passwords_and_is_idempotent(self):
        with closing(sqlite3.connect(self.database_path)) as connection, connection:
            connection.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("alice", "senha-legada"),
            )

        self.assertEqual(migrar_senhas_legadas(self.database_path), 1)
        with closing(sqlite3.connect(self.database_path)) as connection, connection:
            stored_password = connection.execute(
                "SELECT password FROM usuarios WHERE username = ?", ("alice",)
            ).fetchone()[0]

        self.assertNotEqual(stored_password, "senha-legada")
        self.assertTrue(verificar_senha("senha-legada", stored_password))
        self.assertEqual(migrar_senhas_legadas(self.database_path), 0)


if __name__ == "__main__":
    unittest.main()
