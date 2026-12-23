# Last Airport: Survival — Datenschutzerklärung

**Gültig ab:** 23. Dezember 2026

Diese Datenschutzerklärung erläutert, wie TuncerStudio („wir“, „uns“) Ihre personenbezogenen Daten erhebt, verwendet, weitergibt und schützt, wenn Sie das Mobilspiel **Last Airport: Survival** (Android-Paket `com.erenfrt.lastairport`), seine Spielserver und seinen Webshop (der „Dienst“) nutzen. Mit der Nutzung des Dienstes bestätigen Sie, diese Erklärung gelesen zu haben. Die Regeln zur Nutzung des Dienstes finden Sie in den [Nutzungsbedingungen](sartlar.html).

Verantwortlicher: **TuncerStudio** — Kontakt: **tuncerstudio@gmail.com**

## 1. Welche Daten wir erheben

**Kontodaten**

- Die vom Spiel erzeugte 10-stellige Spieler-ID und Charakter-IDs.
- Der geheime Schlüssel Ihres Gastkontos, der auf Ihrem Gerät gespeichert ist. Unser Server speichert nur einen nicht umkehrbaren Hash dieses Schlüssels.
- Wenn Sie Ihr Konto mit Google verknüpfen, die Kontokennung, die Google uns übermittelt. Ihr Google-Passwort sehen wir nie.
- Der von Ihnen gewählte Spielername, Avatar sowie Allianzname und -kürzel.

**Spieldaten**

- Ihr Fortschritt: Gebäude, Ressourcen, Helden, Truppen, Forschung, Inventar, VIP-Stufe, Event- und Ranglistenergebnisse.
- Aufzeichnungen Ihrer Aktionen im Spiel (serverseitig geprüft, um Cheats und Fehler zu erkennen).
- Eingelöste Geschenkcodes, Ihre Event-Teilnahmen sowie Aufzeichnungen zu Servertransfers und Serverzusammenlegungen.
- Ihre Spieleinstellungen: Sprache, Benachrichtigungen, Chat-Privatsphäre, Ausgabenerinnerung.

**Kommunikation**

- Welt-, Allianz-, Gruppen- und Privatchat-Nachrichten, Spielpost und Allianzankündigungen.
- Ihre Freundesliste, Spitznamen, die Sie Freunden geben, Freundschaftsanfragen, Gruppenmitgliedschaften, Blockierliste und Einstellungen für Privatnachrichten (Anheften, Stummschalten, Nachrichten von Fremden).
- Meldungen, die Sie senden oder die über Sie eingehen, Moderationsentscheidungen und Einsprüche.
- Ziehen Sie eine eigene Nachricht innerhalb von 2 Minuten nach dem Senden zurück, wird ihr Text gelöscht. Eine von einem Moderator gelöschte Nachricht wird mit Begründung in den Meldungsdatensatz kopiert und zur Prüfung aufbewahrt.
- Erhalten Sie eine Moderator- oder Administratorrolle, wird jede Ihrer Moderationsaktionen (wer, was, wann) in einem Aktionsprotokoll gespeichert.
- Ihre Chat-Übersetzungseinstellungen und die zur Übersetzung gesendeten Nachrichtentexte.

**Kaufdaten**

- Ihr Kaufverlauf, Abo- und Zeitkartenstatus, Erstattungs- und Rückbuchungsdaten.
- Bei Käufen über Google Play: Bestellnummer, Kauftoken, Produkt, Datum und Betrag. Ihre Karten- oder Bankdaten erreichen uns nicht; Google wickelt die Zahlung ab.
- Im Webshop: Ihre Spieler-ID, der einmalige 6-stellige Anmeldecode, der an Ihre Spielpost gesendet wird, sowie gekauftes Produkt und Betrag. Zahlungen wickelt ein Zahlungsdienstleister ab; wir speichern keine Kartendaten.

**Technische Daten**

- IP-Adresse, Gerätemodell, Betriebssystem und Version, Spielversion, Sprach- und Regionseinstellung, Anmeldezeiten, Sitzungstokens und Fehlerprotokolle.
- Das Benachrichtigungstoken Ihres Geräts (Firebase Cloud Messaging), damit wir Benachrichtigungen senden können. Das Token wird mit Ihrem Charakter auf unserem Server gespeichert.
- Wenn das Spiel abstürzt, ein Absturzbericht: Gerätemodell, Android-Version, Spielversion, Stacktrace des Fehlers, Absturzzeit und Firebase-Installations-ID (Firebase Crashlytics).
- **Nur wenn Sie in den Einstellungen „Werbemessung“ einschalten:** erster Start, Abschluss des Tutorials, Kontrollturm-Stufe, Käufe (Produkt und Betrag), die Werbe-ID Ihres Geräts, Firebase-Installations-ID und ein aus Ihrer IP-Adresse abgeleiteter ungefährer Standort (Land/Stadt) (Firebase Analytics).

**Support-Korrespondenz**

- Ihre Support-Anfragen im Spiel (Textnachricht), die Ticketnummer sowie automatisch hinzugefügte Konto-, Server- und Geräteinformationen. Das Support-Formular nimmt derzeit keine Foto- oder Videoanhänge an.
- Ihre E-Mail-Adresse und der Inhalt Ihrer Nachrichten, wenn Sie uns per E-Mail schreiben.

**Profilbild**

- Ihr Profilbild, falls Sie eines hochladen (Details in Abschnitt 2).

**Im Spiel wird keine Werbung angezeigt.** Das Spiel nutzt die **Firebase**-Dienste von Google für Benachrichtigungen, Absturzberichte und, nur mit Ihrer Erlaubnis, Werbemessung (Details in Abschnitt 3). Welche Geräteberechtigungen warum angefragt werden, erklärt Abschnitt 2.

## 2. Geräteberechtigungen, Fotos und Profilbild

Das Spiel fragt eine Berechtigung nur dann an, wenn Sie die Funktion nutzen möchten, die sie benötigt. Lehnen Sie ab, können Sie ohne diese Funktion weiterspielen. Berechtigungen können Sie jederzeit unter **Einstellungen > Apps > Last Airport: Survival > Berechtigungen** auf Ihrem Telefon widerrufen.

| Berechtigung | Wann sie angefragt wird | Wofür sie verwendet wird |
| --- | --- | --- |
| Internet und Netzwerkstatus | Immer (keine Abfrage) | Verbindung zum Spielserver, Speichern des Fortschritts, Chat und Käufe |
| Fotos und Medien (Galerie) | Wenn Sie ein Profilbild auswählen | Nur das **von Ihnen ausgewählte** Foto erhalten. Ab Android 13 wird die Fotoauswahl des Systems verwendet; das Spiel sieht Ihre Galerie nicht vollständig. Bei älteren Android-Versionen wird eine Speicher-/Medien-Leseberechtigung angefragt, gelesen wird aber nur die ausgewählte Datei. |
| Benachrichtigungen | Beim ersten Start des Spiels (ab Android 13) | Sie benachrichtigen, wenn Ihr Flughafen angegriffen wird, während das Spiel geschlossen ist; Abschluss von Bau/Forschung, Event- und Chat-Benachrichtigungen. Welche Sie erhalten, wählen Sie in den Spieleinstellungen; die Berechtigung können Sie in den Telefoneinstellungen abschalten. |
| Werbe-ID (AD_ID) | Keine eigene Abfrage | Wird nur gelesen, wenn Sie in den Einstellungen „Werbemessung“ einschalten, um zu messen, wie viele Spieler die externe Werbung für das Spiel bringt. Ist die Messung aus, wird sie weder gelesen noch gesendet. Sie können Ihre Werbe-ID in den Google-Einstellungen Ihres Telefons zurücksetzen oder löschen. |
| Google-Play-Abrechnung | Beim Kauf | Zahlung und Kaufprüfung über Google Play |
 Wenn Sie die Werbemessung einschalten, leitet Google aus Ihrer IP-Adresse nur einen ungefähren Standort auf Land- und Stadtebene ab; Ihr GPS-Standort wird nie erhoben.
Das Spiel **greift nicht auf Ihren Standort, Ihre Kontakte, Ihr Mikrofon, Anrufprotokolle, SMS oder andere Apps zu.** Es durchsucht, listet oder lädt nie selbstständig Fotos aus Ihrer Galerie hoch.

**Wie Ihr Profilbild verarbeitet wird**

- **Was erhoben wird:** Nur das eine Bild, das Sie als Profilbild auswählen. Es wird auf Ihrem Gerät zugeschnitten und verkleinert; versteckte Angaben im Foto wie Standort, Gerätemodell und Aufnahmedatum (EXIF-Metadaten) werden vor dem Hochladen entfernt.
- **Wo es gespeichert wird:** Auf unseren Servern, verknüpft mit Ihrem Konto.
- **Wer es sieht:** Ihr Foto ist nur für Sie sichtbar, bis unser Team es geprüft und freigegeben hat. Danach ersetzt es Ihren Avatar und **ist für andere Spieler sichtbar** – im Profil, im Chat, in Allianzlisten, Ranglisten und auf der Karte. Laden Sie kein Foto hoch, das andere nicht sehen sollen.
- **Moderation:** Fotos können automatisch und/oder manuell von unserem Team geprüft werden. Spieler können unangemessene Fotos melden. Fotos, die gegen die Nutzungsbedingungen verstoßen (z. B. Nacktheit, Gewalt, Hass, fremde Gesichter oder persönliche Daten), werden ohne Ankündigung entfernt, und Ihr Konto kann sanktioniert werden.
- **Speicherdauer:** Ihr Foto wird gespeichert, bis Sie es ändern oder entfernen. Ein ersetztes oder entferntes Foto wird innerhalb von 30 Tagen von unseren Servern gelöscht. Ein gemeldetes Foto kann bis zum Abschluss der Prüfung aufbewahrt werden.
- **Löschung:** Sie können Ihr Profilbild jederzeit entfernen und zu einem der vorgegebenen Avatare zurückkehren. Bei Löschung Ihres Kontos wird auch Ihr Foto gelöscht.
- **Keine andere Nutzung:** Wir verwenden Ihr Foto nicht für Gesichtserkennung, Werbung oder KI-Training und verkaufen es nicht.

## 3. Firebase-Dienste (Google)

Im Spiel gibt es keine Werbung. Wir bewerben das Spiel in anderen Apps und auf Websites. Das Spiel nutzt drei Firebase-Dienste von Google. Google ist dabei ein Dienstleister, der Daten in unserem Auftrag verarbeitet.

**Firebase Cloud Messaging (Benachrichtigungen)**

- **Wann aktiv:** Wenn Sie Benachrichtigungen erlaubt haben.
- **Daten:** Das Benachrichtigungstoken Ihres Geräts, gespeichert auf unserem Server mit Ihrem Charakter.
- **Wozu:** Um Sie zu benachrichtigen, wenn Ihr Flughafen angegriffen wird, während das Spiel geschlossen ist (höchstens 1 Benachrichtigung pro Minute). Benachrichtigungen mit festem Zeitpunkt (z. B. Gebäude fertig) werden direkt auf Ihrem Telefon geplant.
- **Abschalten:** Benachrichtigungseinstellungen im Spiel oder Benachrichtigungsberechtigung des Telefons.

**Firebase Crashlytics (Absturzberichte)**

- **Wann aktiv:** Immer; ein Bericht wird nur bei einem Absturz oder schweren Fehler gesendet.
- **Daten:** Gerätemodell, Android-Version, Spielversion, Stacktrace, Absturzzeit und Firebase-Installations-ID. Spielername, Nachrichten und Zahlungsdaten werden nicht gesendet.
- **Wozu:** Fehler, die das Spiel abstürzen lassen, finden und beheben (berechtigtes Interesse).

**Firebase Analytics (Werbemessung)**

- **Wann aktiv:** **Standardmäßig aus.** Nur wenn Sie **Einstellungen > Werbemessung** einschalten.
- **Daten:** Erster Start, Abschluss des Tutorials, Kontrollturm-Stufe, Käufe (Produkt und Betrag), Werbe-ID, Firebase-Installations-ID, ungefährer Standort aus der IP-Adresse (Land/Stadt), Geräte- und Spielversion.
- **Wozu:** Messen, welche unserer externen Anzeigen Spieler ins Spiel bringen. Keine Nutzung für personalisierte Werbung (die Einwilligung zur Anzeigenpersonalisierung ist immer aus). Chat- und Spielnachrichten werden nicht gesendet.
- **Rechtsgrundlage und Widerruf:** Einwilligung. Sobald Sie den Schalter ausschalten, werden keine neuen Daten gesendet.

Wie Google Daten verarbeitet: [Google-Datenschutzerklärung](https://policies.google.com/privacy) und [Firebase-Datenschutzinformationen](https://firebase.google.com/support/privacy).


## 4. Wofür wir Ihre Daten verwenden

| Zweck | Rechtsgrundlage |
| --- | --- |
| Konto erstellen, Fortschritt speichern und zwischen Geräten übertragen | Vertragserfüllung |
| Käufe prüfen, ausliefern und Erstattungen bearbeiten | Vertragserfüllung, rechtliche Verpflichtung |
| Chat, Allianzen, Ranglisten und andere Mehrspielerfunktionen betreiben | Vertragserfüllung |
| Cheats, Betrug, Kontoübernahmen und Missbrauch verhindern; Chat moderieren | Berechtigtes Interesse |
| Fehler beheben, das Spiel ausbalancieren und verbessern | Berechtigtes Interesse |
| Ihr gewähltes Profilbild speichern und anderen Spielern zeigen | Vertragserfüllung (Sie laden es freiwillig hoch) |
| Profilbilder auf unangemessene Inhalte prüfen | Berechtigtes Interesse |
| Ihre Support-Anfragen beantworten | Vertragserfüllung, berechtigtes Interesse |
| Sicherheitshinweis bei Anmeldung von einem neuen Gerät senden | Berechtigtes Interesse |
| Fehler anhand von Absturzberichten finden (Crashlytics) | Berechtigtes Interesse |
| Angriffsbenachrichtigungen bei geschlossenem Spiel senden (Cloud Messaging) | Vertragserfüllung; Benachrichtigungsberechtigung (Einwilligung) |
| Wirkung der externen Werbung für das Spiel messen (Analytics) | Einwilligung (Einstellungen > Werbemessung); jederzeit widerrufbar |
| Benachrichtigungen senden | Geräteberechtigung (Einwilligung); jederzeit abschaltbar |
| Rechtliche Anfragen erfüllen und Buchhaltungsunterlagen führen | Rechtliche Verpflichtung |

## 5. Was andere Spieler sehen können

Ihr Spielername, Avatar oder Profilbild, Ihre VIP-Stufe, Spieler-ID, Allianz, Machtwert, Ranglisten, Ihr Flughafen auf der Karte und Nachrichten in öffentlichen Chats sind für andere Spieler sichtbar. Gemeldete Nachrichten und zugehörige Aufzeichnungen können zur Prüfung von unserem Team und von **ehrenamtlichen Spieler-Moderatoren** eingesehen werden. Moderatoren sehen nur Chat-Meldungen und gemeldete Nachrichten; auf Ihre Konto-, Kauf-, Support- und persönlichen Daten haben sie keinen Zugriff. Bei einem Servertransfer oder einer Serverzusammenlegung werden Ihre Spieldaten auf den neuen Server übertragen und sind dort für Spieler sichtbar. Bitte teilen Sie im Chat keine persönlichen Daten (Telefon, Adresse, E-Mail usw.).

## 6. An wen wir Daten weitergeben

Wir **verkaufen** Ihre personenbezogenen Daten **nicht**. Wir geben sie nur im erforderlichen Umfang weiter an:

- **Google (Firebase und Google Play):** zur Prüfung von Google-Play-Käufen, für die Google-Anmeldung, Benachrichtigungen, Absturzberichte und, nur mit Ihrer Erlaubnis, Werbemessung.
- **Google Cloud:** Unsere Spielserver und Datenbank laufen im Google-Cloud-Rechenzentrum Frankfurt (Deutschland).
- **Zahlungsdienstleister:** zur Abwicklung von Zahlungen im Webshop.
- **Bildmoderationsdienst:** falls genutzt, nur das hochgeladene Profilbild zur Prüfung auf unangemessene Inhalte.
- **Übersetzungsdienst:** nur der Nachrichtentext, wenn Sie die Chat-Übersetzung nutzen.
- **Behörden:** wenn gesetzlich vorgeschrieben oder zum Schutz unserer Rechte und unserer Spieler erforderlich.

Unsere Dienstleister verarbeiten Daten nur nach unseren Weisungen und im Einklang mit dieser Erklärung.

## 7. Internationale Übermittlungen

Unsere Spielserver befinden sich in der Europäischen Union (Deutschland). Für Spieler in der Türkei bedeutet das eine Übermittlung ins Ausland; sie erfolgt mit den Garantien nach Art. 9 KVKK (Standardverträge). Firebase und andere Dienstleister können Daten auch in anderen Ländern, einschließlich der USA, verarbeiten; diese Übermittlungen stützen sich auf die von KVKK und DSGVO geforderten Garantien wie Standardvertragsklauseln und das EU-US Data Privacy Framework.

## 8. Speicherdauer

- Konto- und Spieldaten werden gespeichert, solange Ihr Konto besteht.
- Nach einem Antrag auf Kontolöschung gilt eine Wartezeit von 30 Tagen, in der Sie den Antrag zurückziehen können. Danach werden Ihre Konto- und Spieldaten innerhalb von 30 Tagen gelöscht oder anonymisiert.
- Kauf- und Rechnungsunterlagen werden für die gesetzlich vorgeschriebene Dauer aufbewahrt.
- Server- und Allianzchat-Nachrichten werden 30 Tage, Privatnachrichten 90 Tage gespeichert. Gemeldete Nachrichten werden bis zum Abschluss der Prüfung nicht gelöscht.
- Profilbild: bis Sie es ändern oder entfernen; ein altes Foto wird innerhalb von 30 Tagen gelöscht.
- Support-Anfragen werden bis zu 1 Jahr nach Abschluss des Tickets gespeichert.
- Meldungs- und Sanktionsdaten werden bis zu 1 Jahr gespeichert, um wiederholten Missbrauch zu verhindern.
- Freundesliste und Spitznamen: bis Sie sie entfernen oder Ihr Konto gelöscht wird.
- Moderations-Aktionsprotokoll: 1 Jahr.
- Technische und Sicherheitsprotokolle werden bis zu 90 Tage gespeichert.
- Benachrichtigungstoken: bis Sie sich abmelden, das Spiel deinstallieren oder Ihr Konto gelöscht wird; ungültige Tokens werden gelöscht.
- Absturzberichte: von Google 90 Tage gespeichert.
- Daten der Werbemessung: in Google Analytics 2 Monate gespeichert.

## 9. Sicherheit

Verbindungen zu unserem Server sind verschlüsselt (HTTPS), geheime Schlüssel werden gehasht gespeichert, bei jeder neuen Anmeldung wird die Sitzung des vorherigen Geräts beendet, und der Zugriff auf Daten ist beschränkt. Kein System ist völlig sicher, aber wir treffen angemessene technische und organisatorische Maßnahmen zum Schutz Ihrer Daten.

## 10. Kinder

Der Dienst richtet sich nicht an Kinder unter 13 Jahren, und wir erheben wissentlich keine Daten von Kindern unter 13. Wenn Ihr Land für digitale Dienste ein höheres Alter vorschreibt (in Deutschland für die Einwilligung 16 Jahre), gilt dieses. Wenn Sie glauben, dass ein Kind unter 13 uns Daten übermittelt hat, kontaktieren Sie uns, und wir löschen sie.

## 11. Ihre Rechte

Nach Art. 11 des türkischen Gesetzes Nr. 6698 (KVKK) und, wenn Sie sich in der EU/im EWR befinden, nach der DSGVO haben Sie das Recht auf: Auskunft, ob Ihre Daten verarbeitet werden, Zugang zu Ihren Daten und eine Kopie davon, Berichtigung oder Löschung, Einschränkung der Verarbeitung oder Widerspruch, Datenübertragbarkeit, Widerruf einer Einwilligung sowie Beschwerde bei der zuständigen Datenschutzbehörde.

Ihre Einwilligung zur Werbemessung können Sie jederzeit widerrufen, indem Sie im Spiel **Einstellungen > Werbemessung** ausschalten.

Senden Sie Ihre Anfrage mit Ihrer Spieler-ID an **tuncerstudio@gmail.com**. Wir antworten innerhalb von 30 Tagen nach Prüfung Ihrer Identität.

## 12. Konto löschen

Sie können die Kontolöschung im Spiel unter **Profil > Konto > Konto löschen** beantragen oder, ohne das Spiel zu installieren, eine E-Mail mit dem Betreff „Antrag auf Kontolöschung“ und Ihrer Spieler-ID an **tuncerstudio@gmail.com** senden. Ihr Konto wird 30 Tage nach Prüfung und Bestätigung des Antrags durch unser Support-Team gelöscht; bis dahin können Sie den Antrag zurückziehen. Nach der Löschung sind Ihr Fortschritt, gekaufte Inhalte und Spielwährungen dauerhaft verloren und können nicht wiederhergestellt werden. Kaufunterlagen können für die gesetzliche Dauer und Sanktionsdaten für die oben genannten Fristen aufbewahrt werden, um wiederholten Missbrauch zu verhindern.

## 13. Änderungen dieser Erklärung

Wir können diese Erklärung von Zeit zu Zeit aktualisieren. Wesentliche Änderungen kündigen wir im Spiel an. Die aktuelle Fassung wird stets auf dieser Seite veröffentlicht, mit aktualisiertem Gültigkeitsdatum oben.

## 14. Kontakt

TuncerStudio — **tuncerstudio@gmail.com**
