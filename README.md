# Opdracht 5 hashing demo

Dit project bevat één script, `assignment.py`, dat laat zien hoe je voor opdracht 5 een wachtwoord kunt hashen met Argon2, bcrypt en scrypt (via `hashlib`). Alle hashes worden Base64-gecodeerd om de stringlengtes eenvoudig te vergelijken.

## Installatie

- Maak een virtuele omgeving: `python -m venv .venv`
- Activeer: `source .venv/bin/activate` (Windows: `.venv\\Scripts\\activate`)
- Installeer optionele extra's: `pip install -r requirements.txt`  
  (standaardbibliotheek volstaat voor scrypt; argon2/bcrypt zijn optioneel)

## Gebruik

- Voer het script uit: `python assignment.py`
- Standaard wachtwoord: `IkProgrammeerGraagInPython3.12!`
- Output:
  - Voor elk beschikbaar algoritme een Base64-hash; ontbrekende bibliotheken geven een melding.
  - Een eenvoudige check met 1000 hashes via het eerste beschikbare algoritme (voorkeur: Argon2 > bcrypt > scrypt). Het script print de eerste twee hashes, vergelijkt ze op gelijkheid/lengte en controleert of alle 1000 verschillend zijn.

## Wat te onthouden

- Salts worden elke run willekeurig gekozen, dus de hashes veranderen telkens maar blijven even lang.
- `hashlib.scrypt` wordt gebruikt met standaard parameters (`n=2**14`, `r=8`, `p=1`, `dklen=32`). Als jouw Python-build geen `hashlib.scrypt` heeft, verschijnt er een ImportError.
- Argon2 gebruikt de standaardinstellingen van `argon2-cffi`'s `PasswordHasher`; bcrypt gebruikt `bcrypt.gensalt()` met standaard cost.

## Zelf aanpassen

- Pas het wachtwoord aan in `assignment.py` (variabele `password` in `main`).
- Verhoog bijvoorbeeld de Argon2-kosten (`time_cost`, `memory_cost`, `parallelism`) of het aantal te genereren hashes (`generate_many(password, n)`).
