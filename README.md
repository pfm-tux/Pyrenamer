# Pyrenamer
Rinomina in massa i file di una cartella con numerazione automatica.

L'estensione di ogni file resta SEMPRE intatta.

**Esempi:**

```./rinomina.py ~/Foto/vacanza -n Vacanza_Sardegna``` </br>

```./rinomina.py ~/Foto -n img -c 4 -i 10 -s "-" --anteprima``` </br>

```./rinomina.py . -n foto --ordina data --tutti``` </br>

---

<h1>Scarica il File .py</h1>

Rendilo eseguibile:

```bash
chmod +x rinomina.py
```

Esegui il file nella cartella.

---
 


Con il comando

```bash
./rinomina.py -h
```

ottieni il menu delle opzioni:

  <span style="color:fff8c4">-h, --help</spam>
 
   show this help message and exit
 
  <span style="color:fff8c4">-n, --nome NOME</spam>
 
   nuovo nome base (es. 'Vacanza')
 
  <span style="color:fff8c4">-c, --cifre CIFRE</spam>
  
  quante cifre per la numerazione (default: 3 -> 001, 002, ...)
 
  <span style="color:fff8c4">-i, --inizio</spam>
  
  INIZIO   numero di partenza (default: 1)
 
  <span style="color:fff8c4">-s, --separatore SEPARATORE </spam>

  separatore tra nome e numero (default: '_'; usa '' per nessuno)
 
  <span style="color:fff8c4">-o, --ordina {nome,data}</spam>

  ordine di numerazione: per nome o per data di modifica (default: nome)
 
  <span style="color:fff8c4">-t, --tutti</spam>
  
  rinomina TUTTI i file, non solo le foto
 
  <span style="color:fff8c4">-a, --anteprima</spam>
  
  mostra cosa verrebbe fatto, senza rinominare nulla
 
  <span style="color:fff8c4">-y, --si</spam>
  
  non chiedere conferma