# QuantumShield

A Quantum Key Distribution (BB84) system for secure key exchange and eavesdropper detection.
Information Security project, **Group 10**. Submitted to Mr Farooq Javed.

| Member | Roll no. |
|---|---|
| Anas Khan | R042 |
| Muhammad Samiullah | R048 |

## What it does
Alice and Bob share a secret key using the BB84 protocol. If an attacker (Eve) intercepts the qubits,
the quantum bit error rate (QBER) rises to about 25% and the key is discarded. A safe key is hashed
(SHA-256) into an AES-256-GCM key that encrypts the message. A Flask dashboard shows every step.

## Project structure
```
app.py            Flask API (Phase 5.1)
bb84.py           BB84 simulation, sifting, QBER (Phases 2 and 3)
crypto_utils.py   Key derivation and AES encryption (Phase 4)
db.py             SQLite session logging (Phase 5.3)
templates/        Dashboard UI (Phase 5.2)
tests/            Unit tests (Phase 6)
```

## Run it
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Demo script
1. Eve OFF, run: QBER 0%, key accepted, Bob decrypts the message.
2. Eve ON, run: QBER about 25%, attack detected, key discarded.
3. Click "Compare with vs without Eve" for the chart.

## Limitations
Simulation only (real QKD needs optical hardware); noise and distance are not modelled;
the public channel is assumed authenticated.

## Contributions
| Member | Work |
|---|---|
| Anas Khan | Research and requirements, dashboard UI (`templates/index.html`), comparison chart and SQLite logging (`db.py`), testing, report and presentation |
| Muhammad Samiullah | BB84 engine and key sifting (`bb84.py`), encryption layer (`crypto_utils.py`), Flask API (`app.py`), unit tests (`tests/`) |
