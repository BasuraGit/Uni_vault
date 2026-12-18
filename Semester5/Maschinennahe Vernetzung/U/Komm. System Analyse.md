#### Aufgabe 1
· Wo können die Daten auf Schicht 2 aufgezeichnet werden? 
	An der NIC oder auf dem Medium

· Was gehört zur Schicht 2? 
	Fehlererkennung
	MAC
	Physische Adressierung
	Fragmentierung

· Welche Buszugriffsverfahren kennen Sie? 
	zentral gesteuert
	wettbewerbsgesteuert
	deterministisch bzw. koordiniert
	
· Welche Sicherungsverfahren kennen Sie?
	CRC
	Kreuzparität
	

#### Aufgabe 2
· Bestimmen Sie das Buszugriffsverfahren des untersuchten Bussystems
	zentral gesteuert und deterministisch
	Summenrahmenverfahren
	
· Beschreiben Sie die Funktionsweise des Buszugriffsverfahrens 
	Master schickt Ethernet Frame mit vorgefertigter Struktur und Feldern für einzelnen Slaves, Die Slaves können in Wirespeed Daten herausnehmen und reinlegen und leiten das Paket an den nächsten Slave weiter. Am Ende erhält der Master wieder den veränderten Frame.
	
· Wie ist die physikalische Adressierung realisiert? 
	Bevor im Anlauf Stationsadressen vom Master an die Slaves vergeben wurden, wird per Automatischer Inkrementierung über die Position im Ring addressiert. Die vergebenen Stationsadressen werden in einem 16-Bit Adress Feld innerhalb der EtherCAT Command Header mitgeteilt
	
· Wie ist das Frame des untersuchten Bussystems aufgebaut? 
![[Edgar Jaeger - Industrial Ethernet (Kap. 4 EtherCAT).pdf#page=25&rect=2,305,340,485|Edgar Jaeger - Industrial Ethernet (Kap. 4 EtherCAT), p.25]]
	
· Welche Frametypen gibt es beim untersuchten Bussystem?
	- Ethernet Frame
	- EtherCAT Frame
		- EtherCAT Datagramme
			- zyklische Prozessdaten - Typ 0x1
			- EtherCAT Automation Protocol - Typ 0x2
				EtherCAT spezifische azyklische Daten
			- Mailbox - Typ 0x5
				Generelle azyklische Daten
				- CANopen
				- usw.
· Wie ist die Fehlersicherung des untersuchten Bussystems realisiert?
	CRC des Ethernet Frames
· Geben Sie ein Beispiel für das Fehlersicherungsverfahren Ihres Bussystems
	Nachfrage Lücke was gemeint ist: Beispielrechnung?
	CRC ist ja sehr handelsüblich
· Wie ist die Hammingdistanz Ihres Bussystems?
	5 bei Frames kleiner 317,75 Byte
	sonst 4
· Wie viele Fehler können erkannt und wie viele korrigiert werden?
	 3 oder 4 Fehler erkennen
	 1 Fehler korrigieren
	 Bündelfehler bis einschließlich Länge 32 erkennen 