Art. 6
(Interfaccia IRI – HI2)

1.
Gli IRI contengono le informazioni di controllo prodotte dalla rete dell’Operatore e, in
particolare:
a) il Target e le altre parti coinvolte nella comunicazione;
b) i servizi utilizzati dal Target;
c) le informazioni di correlazione tra il CC e gli IRI;
d) la marcatura oraria contenente data e ora (Time Stamp).
2.
A titolo esemplificativo, sono di seguito riportate alcune tipologie di IRI per una
comunicazione su rete mobile:
a) IRI-BEGIN: inizio di una comunicazione o tentativo di comunicazione
b) IRI-CONTINUE: notifica di comunicazione attiva
c) IRI-END: conclusione di una comunicazione o tentativo di comunicazione
d) IRI-REPORT: eventi non relativi ad una comunicazione (servizi supplementari, SMS)
3.
La trasmissione degli IRI avviene conformemente alla raccomandazione ETSI TS 101 671,
ovverosia;
a) mediante l’invio tramite protocollo FTP con stack protocollare TCP/IP nel formato ASN.1,
oppure,
b) mediante l’invio tramite connessione IP streaming, all’interno della stessa VPN, su porta
dedicata quale, a titolo esemplificativo, su porta 12500.

