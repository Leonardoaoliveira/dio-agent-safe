import hashlib
import hmac
import secrets
import sqlite3
from pathlib import Path


_DATABASE = "banco_de_dados.db"
_HASH_ALGORITHM = "pbkdf2_sha256"
_HASH_ITERATIONS = 600_000
_MIN_HASH_ITERATIONS = 100_000
_MAX_HASH_ITERATIONS = 1_000_000
_SALT_BYTES = 16
_HASH_BYTES = 32


def gerar_hash_senha(senha: str) -> str:
    """Cria um hash PBKDF2 com salt aleatório para armazenar no banco."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")

    salt = secrets.token_bytes(_SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _HASH_ITERATIONS, dklen=_HASH_BYTES
    )
    return f"{_HASH_ALGORITHM}${_HASH_ITERATIONS}${salt.hex()}${digest.hex()}"


def _decodificar_hash(valor: str):
    try:
        algoritmo, iteracoes_texto, salt_texto, digest_texto = valor.split("$")
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_texto)
        digest = bytes.fromhex(digest_texto)
    except (AttributeError, TypeError, ValueError):
        return None

    if (
        algoritmo != _HASH_ALGORITHM
        or not _MIN_HASH_ITERATIONS <= iteracoes <= _MAX_HASH_ITERATIONS
        or len(salt) != _SALT_BYTES
        or len(digest) != _HASH_BYTES
    ):
        return None

    return iteracoes, salt, digest


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Verifica a senha usando comparação constante e rejeita formatos inválidos."""
    if not isinstance(senha, str):
        return False

    dados_hash = _decodificar_hash(hash_armazenado)
    if dados_hash is None:
        return False

    iteracoes, salt, digest_esperado = dados_hash
    digest_recebido = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes, dklen=_HASH_BYTES
    )
    return hmac.compare_digest(digest_recebido, digest_esperado)


def migrar_senhas_legadas(caminho_banco: str | Path = _DATABASE) -> int:
    """Converte, em uma transação, senhas antigas em hashes PBKDF2.

    Execute uma vez antes de ativar o novo fluxo de login. A migração é
    idempotente; senhas já no formato PBKDF2 não são alteradas.
    """
    conexao = sqlite3.connect(caminho_banco)
    try:
        conexao.execute("PRAGMA secure_delete = ON")
        with conexao:
            linhas = conexao.execute(
                "SELECT rowid, password FROM usuarios"
            ).fetchall()
            atualizacoes = []

            for rowid, senha_legada in linhas:
                if not isinstance(senha_legada, str):
                    raise ValueError(
                        "A migração encontrou uma senha nula ou não textual."
                    )

                if senha_legada.startswith(f"{_HASH_ALGORITHM}$"):
                    if _decodificar_hash(senha_legada) is None:
                        raise ValueError(
                            "A migração encontrou um hash PBKDF2 inválido."
                        )
                    continue

                atualizacoes.append((gerar_hash_senha(senha_legada), rowid))

            conexao.executemany(
                "UPDATE usuarios SET password = ? WHERE rowid = ?", atualizacoes
            )

        return len(atualizacoes)
    finally:
        conexao.close()


def fazer_login(
    usuario: str, senha: str, caminho_banco: str | Path = _DATABASE
) -> str:
    """Autentica comparando a senha informada somente com o hash armazenado."""
    conexao = sqlite3.connect(caminho_banco)
    try:
        resultado = conexao.execute(
            "SELECT password FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        ).fetchone()
    finally:
        conexao.close()

    if resultado is not None and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."

