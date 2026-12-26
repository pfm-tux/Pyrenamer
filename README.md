# Pyrenamer
Rinomina in massa i file di una cartella con numerazione automatica.

L'estensione di ogni file resta SEMPRE intatta.

**Esempi:**

```./rinomina.py ~/Foto/vacanza -n Vacanza_Sardegna``` </br>

```./rinomina.py ~/Foto -n img -c 4 -i 10 -s "-" --anteprima``` </br>

```./rinomina.py . -n foto --ordina data --tutti``` </br>

Scarica il File .py

Rendilo eseguibile:

```chmod +x rinomina.py```

Esegui il file nella cartella.

con il comando

```./rinomina.py -h```

ottieni le opzioni

  -h, --help            show this help message and exit

  -n, --nome NOME       nuovo nome base (es. 'Vacanza')

  -c, --cifre CIFRE     quante cifre per la numerazione (default: 3 -> 001, 002, ...)

  -i, --inizio INIZIO   numero di partenza (default: 1)

  -s, --separatore SEPARATORE
 
                        separatore tra nome e numero (default: '_'; usa '' per nessuno)
  -o, --ordina {nome,data}
 
                        ordine di numerazione: per nome o per data di modifica (default: nome)

  -t, --tutti           rinomina TUTTI i file, non solo le foto

  -a, --anteprima       mostra cosa verrebbe fatto, senza rinominare nulla

  -y, --si              non chiedere conferma