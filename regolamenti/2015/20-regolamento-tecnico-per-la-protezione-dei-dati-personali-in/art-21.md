Art. 21
(Regole tecniche applicabili al flusso dei dati tra IF e AC)

1.
Le Istituzioni finanziarie sono tenute a reperire le informazioni all’interno dei loro database
privati e a predisporre un flusso che abbia la seguente struttura:
a) un blocco iniziale conforme allo standard XML dell’Allegato 3 del Common Reporting Standard
OCSE (CRS);
b) un blocco finale che riporti le seguenti informazioni statistiche reperibili sulla base dei dati che
hanno formato il blocco di cui al punto (a) precedente:
- numero di Paesi rilevati nel periodo come residenze fiscali estere comunicate nel flusso
all’AC;
- per ogni sigla Paese rilevato, secondo lo standard ISO-3166-1 Alpha-2 (ES:IT):
- Periodo di rilevazione (data minima–massima) AAAA-MM-GG-AAAA-MM-GG;
- Numero di “Controlling Persons”.
2.
Il flusso dei dati va denominato con il seguente schema:
<CODICE-COE> + <AAAA-MM-GG>+<HH-MM-SS>.TXT, dove il COE è il Codice Operatore della
IF, AAAA-MM-GG rappresenta la data nella forma anno, mese e giorno, HH-MM-SS rappresenta
l’orario di elaborazione del flusso.

3.
Il flusso dei dati, composto dalle tre sezioni, viene quindi sottoposto a crittografia con
l’apposito programma approvato dall’AC ;
4.
L’incaricato al trattamento, tramite l’accesso al portale della PA, per queste attività, che
avverrà con l’uso di certificati digitali e autenticazione, trasmette il flusso, con la denominazione di
cui al precedente punto 2, al sistema informatico dell’AC;
5.
L’AC tramite i suoi incaricati al trattamento, deve eseguire le seguenti attività:
a) esegue la decrittazione del flusso;
b) esegue la verifica, tramite confronto dell’impronta digitale informatica (HASH), al fine di
accertare che il flusso ricevuto non sia stato alterato nel tempo intercorso tra la trasmissione
effettuata dall’IF e la ricezione dell’AC;
c) esegue un applicativo di “Validazione” al fine di verificare che la sezione dati, nello standard
“XML”, sia stata correttamente riempita sulla base della “User Guide” OCSE.
d) esegue il ricalcolo delle statistiche, al fine di verificare che il calcolo dei dati riassuntivi
effettuate dalla IF sia avvenuto correttamente;
e) Se gli applicativi di validazione e verifica hanno dato risultato positivo, allora il flusso viene
memorizzato nella Banca Dati predisposta a contenere il flusso di dati riservati.
Successivamente dalla stessa Banca Dati verranno elaborati gli smistamenti per l’inoltro alle
singole GE;
f) l’incaricato AC invia all’incaricato della IF, un messaggio di notifica di accettazione con gli
elementi significativi a conferma di correttezza del flusso. Il messaggio viene firmato ed apposta
una marca temporale.
Se, viceversa, le validazioni e le verifiche effettuate dall’AC non avranno fornito una risposta
positiva, allora il flusso viene scartato e salvato temporaneamente in una area dedicata per
essere sottoposto a processo di distruzione dei dati. L’incaricato AC invia all’incaricato dell’IF,
un messaggio di notifica di non accettazione con gli elementi significativi relativi alla non
accettazione. Il messaggio viene firmato ed apposta una marca temporale.

