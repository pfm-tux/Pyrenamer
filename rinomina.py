#!/usr/bin/env python3
"""rinomina.py - Rinomina in massa i file di una cartella con numerazione automatica.

L'estensione di ogni file resta SEMPRE intatta.

Esempi:
    ./rinomina.py ~/Foto/vacanza -n Vacanza_Sardegna
    ./rinomina.py ~/Foto -n img -c 4 -i 10 -s "-" --anteprima
    ./rinomina.py . -n foto --ordina data --tutti
"""

import argparse
import sys
import uuid
from pathlib import Path

# Estensioni considerate "foto" (se non usi --tutti)
ESTENSIONI_FOTO = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tif", ".tiff", ".webp",
    ".heic", ".heif", ".raw", ".cr2", ".nef", ".arw", ".dng",
}


def leggi_argomenti():
    p = argparse.ArgumentParser(
        description="Rinomina in massa i file di una cartella, con numerazione automatica."
    )
    p.add_argument("cartella", nargs="?", default=".",
                   help="cartella con i file da rinominare (default: cartella corrente)")
    p.add_argument("-n", "--nome", required=True,
                   help="nuovo nome base (es. 'Vacanza')")
    p.add_argument("-c", "--cifre", type=int, default=3,
                   help="quante cifre per la numerazione (default: 3 -> 001, 002, ...)")
    p.add_argument("-i", "--inizio", type=int, default=1,
                   help="numero di partenza (default: 1)")
    p.add_argument("-s", "--separatore", default="_",
                   help="separatore tra nome e numero (default: '_'; usa '' per nessuno)")
    p.add_argument("-o", "--ordina", choices=["nome", "data"], default="nome",
                   help="ordine di numerazione: per nome o per data di modifica (default: nome)")
    p.add_argument("-t", "--tutti", action="store_true",
                   help="rinomina TUTTI i file, non solo le foto")
    p.add_argument("-a", "--anteprima", action="store_true",
                   help="mostra cosa verrebbe fatto, senza rinominare nulla")
    p.add_argument("-y", "--si", action="store_true",
                   help="non chiedere conferma")
    return p.parse_args()


def errore(messaggio):
    print(f"Errore: {messaggio}", file=sys.stderr)
    sys.exit(1)


def main():
    args = leggi_argomenti()

    cartella = Path(args.cartella).expanduser().resolve()
    if not cartella.is_dir():
        errore(f"'{cartella}' non è una cartella.")
    if args.cifre < 1:
        errore("--cifre deve essere almeno 1.")
    if args.inizio < 0:
        errore("--inizio non può essere negativo.")
    if "/" in args.nome or "/" in args.separatore:
        errore("il nome e il separatore non possono contenere '/'.")

    # Raccolgo i file (solo nella cartella indicata, non nelle sottocartelle)
    file = [f for f in cartella.iterdir() if f.is_file() and not f.name.startswith(".")]
    if not args.tutti:
        file = [f for f in file if f.suffix.lower() in ESTENSIONI_FOTO]

    if not file:
        errore("nessun file da rinominare trovato (prova con --tutti?).")

    if args.ordina == "data":
        file.sort(key=lambda f: (f.stat().st_mtime, f.name.lower()))
    else:
        file.sort(key=lambda f: f.name.lower())

    # Controllo che le cifre bastino
    ultimo = args.inizio + len(file) - 1
    if len(str(ultimo)) > args.cifre:
        errore(f"con {len(file)} file arrivi a {ultimo}, che ha più di {args.cifre} cifre. "
               f"Usa almeno --cifre {len(str(ultimo))}.")

    # Costruisco il piano: (file attuale, nuovo percorso)
    piano = []
    for k, f in enumerate(file):
        numero = str(args.inizio + k).zfill(args.cifre)
        nuovo = f.with_name(f"{args.nome}{args.separatore}{numero}{f.suffix}")
        piano.append((f, nuovo))

    # Evito di sovrascrivere file esistenti che non fanno parte dell'operazione
    sorgenti = {f for f, _ in piano}
    for _, nuovo in piano:
        if nuovo.exists() and nuovo not in sorgenti:
            errore(f"'{nuovo.name}' esiste già e verrebbe sovrascritto. Operazione annullata.")

    da_fare = [(f, n) for f, n in piano if f != n]
    if not da_fare:
        print("Niente da fare: i file hanno già questi nomi.")
        return

    # Anteprima
    print(f"Cartella: {cartella}\n")
    for f, n in da_fare:
        print(f"  {f.name}  ->  {n.name}")
    print(f"\n{len(da_fare)} file da rinominare.")

    if args.anteprima:
        print("(anteprima: non è stato modificato nulla)")
        return

    if not args.si:
        risposta = input("Procedo? [s/N] ").strip().lower()
        if risposta not in ("s", "si", "sì", "y", "yes"):
            print("Annullato.")
            return

    # Rinomino in due passaggi tramite nomi temporanei, così non ci sono
    # collisioni se i nuovi nomi coincidono con quelli di altri file da rinominare.
    temporanei = []
    for f, n in da_fare:
        tmp = f.with_name(f".tmp_{uuid.uuid4().hex}{f.suffix}")
        f.rename(tmp)
        temporanei.append((tmp, n))
    for tmp, n in temporanei:
        tmp.rename(n)

    print("Fatto!")


if __name__ == "__main__":
    main()
