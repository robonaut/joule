from __future__ import annotations

import base64
import hashlib
import secrets

try:
    from argon2 import PasswordHasher  # type: ignore
except ImportError:
    PasswordHasher = None

try:
    import bcrypt  # type: ignore
except ImportError:
    bcrypt = None


def b64(data: bytes) -> str:
    """Zet bytes om naar een Base64-string."""

    return base64.b64encode(data).decode("ascii")


def hash_argon2(password: str) -> str:
    """Hash een wachtwoord met Argon2 (als de module geïnstalleerd is)."""

    if PasswordHasher is None:
        raise ImportError("argon2-cffi niet geïnstalleerd")

    hasher = PasswordHasher()  # gebruikt standaardinstellingen
    hashed = hasher.hash(password)  # geeft een string terug
    return b64(hashed.encode())  # naar Base64 voor vergelijking


def hash_bcrypt(password: str) -> str:
    """Hash een wachtwoord met bcrypt (als de module geïnstalleerd is)."""

    if bcrypt is None:
        raise ImportError("bcrypt niet geïnstalleerd")

    salt_b = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt_b)
    return b64(hashed)


def hash_scrypt(password: str) -> str:
    """Hash een wachtwoord met scrypt uit hashlib (indien beschikbaar)."""

    if not hasattr(hashlib, "scrypt"):
        raise ImportError("hashlib.scrypt niet beschikbaar in deze Python-build")

    salt_s = secrets.token_bytes(16)
    raw_scrypt = hashlib.scrypt(
        password.encode(),
        salt=salt_s,
        n=2**14,
        r=8,
        p=1,
        dklen=32,
    )
    return b64(raw_scrypt)


def main() -> None:
    """Print hashes met de beschikbare algoritmes."""

    password = "IkProgrammeerGraagInPython3.12!"
    print(f"Wachtwoord: {password}\n")

    try:
        print(f"argon2 : {hash_argon2(password)}")
    except ImportError as exc:
        print(exc)

    try:
        print(f"bcrypt : {hash_bcrypt(password)}")
    except ImportError as exc:
        print(exc)

    try:
        print(f"scrypt : {hash_scrypt(password)}")
    except ImportError as exc:
        print(exc)

    # Naïeve stap uit opdracht 5: 1000 hashes en een simpele check.
    try:
        algo_name, hashes = generate_many(password, 1000)
    except ImportError as exc:
        print(f"\nGeen algoritme voor 1000 hashes: {exc}")
    else:
        eerste = hashes[0]
        tweede = hashes[1]
        print(f"\n{algo_name}: 1000 hashes gemaakt.")
        print(f"Eerste hash: {eerste}")
        print(f"Tweede hash: {tweede}")
        # Simpele vergelijking: zijn ze gelijk en hebben ze dezelfde lengte?
        print(f"Zijn de eerste twee hashes gelijk? {eerste == tweede}")
        print(f"Hebben ze dezelfde lengte? {len(eerste) == len(tweede)}")
        uniek = zijn_uniek(hashes)
        print(f"Alle 1000 hashes verschillend? {uniek}")


def generate_many(password: str, n: int) -> tuple[str, list[str]]:
    """Maak n hashes met het eerst beschikbare algoritme (argon2 > bcrypt > scrypt)."""

    algoritmes = []
    if PasswordHasher is not None:
        algoritmes.append(("argon2", hash_argon2))
    if bcrypt is not None:
        algoritmes.append(("bcrypt", hash_bcrypt))
    if hasattr(hashlib, "scrypt"):
        algoritmes.append(("scrypt", hash_scrypt))

    if not algoritmes:
        raise ImportError("geen hashing bibliotheken geïnstalleerd")

    naam, functie = algoritmes[0]
    lijst = []
    for _ in range(n):
        lijst.append(functie(password))
    return naam, lijst


def zijn_uniek(hashes: list[str]) -> bool:
    """Naïef checken of alle hashes verschillend zijn zonder sets."""

    gezien: list[str] = []
    for h in hashes:
        if h in gezien:
            return False
        gezien.append(h)
    return True


if __name__ == "__main__":
    main()
