"""Erzeugt impressum.html, datenschutz.html, neuigkeiten.html, 404.html (Kopf und Fuß aus index.html) sowie robots.txt,
sitemap.xml, llms.txt und _config.yml. In neuigkeiten.html setzt erst tools/webseite_veroeffentlichen.py die Einträge ein
(Platzhalter, aus der veröffentlichten App, Baustein neuigkeiten). Aufruf im Projektordner (über webseite/): python webseite/werkzeuge/rechtsseiten.py

ADRESSE ist die Adresse der Seite: nach dem Verbinden einer eigenen Domain hier und in index.html umstellen.
Aufbau wie ../imagiclique/webseite/werkzeuge/rechtsseiten.py."""
import io

ADRESSE = 'https://imagicoll.de/'
WURZEL = '/'                             # Pfad der Seite auf dem Server (für 404.html); eigene Domain imagicoll.de seit 18.11.2026
src = io.open('webseite/index.html', encoding='utf-8').read()


def seite(titel, inhalt, wurzel='', robots='noindex', beschreibung=''):
    kopf = src[src.index('<header class="kopf">'):src.index('</header>') + 9]
    fuss = src[src.index('<footer class="fuss">'):src.index('</footer>') + 9]
    ix = wurzel + 'index.html'
    kopf = kopf.replace('href="#"', 'href="%s"' % ix).replace('href="#', 'href="%s#' % ix)
    fuss = (fuss.replace('href="#"', 'href="%s"' % ix)
                .replace('href="impressum.html"', 'href="%simpressum.html"' % wurzel)
                .replace('href="datenschutz.html"', 'href="%sdatenschutz.html"' % wurzel)
                .replace('href="neuigkeiten.html"', 'href="%sneuigkeiten.html"' % wurzel))
    meta = f'<meta name="description" content="{beschreibung}">\n' if beschreibung else ''
    return f'''<!DOCTYPE html>
<html lang="de" data-modus="hell">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://imagicoll.goatcounter.com; object-src 'none'; base-uri 'self'; form-action 'self'">
<title>{titel} · Imagicoll</title>
<meta name="robots" content="{robots}">
{meta}<link rel="icon" href="{wurzel}bilder/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{wurzel}bilder/apple-touch-icon.png">
<script src="{wurzel}modus.js"></script>
<link rel="stylesheet" href="{wurzel}style.css">
</head>
<body>
{kopf}
<main id="inhalt">
  <div class="leuchten" aria-hidden="true"></div>
  <article class="breite"><div class="rechtstext">
{inhalt.strip()}
  </div></article>
</main>
{fuss}
<script src="{wurzel}app.js"></script>
<script src="{wurzel}bausteine/zauberstab.js" data-stern="#06b6d4" data-band="#67e8f9" defer></script>
<script src="{wurzel}bausteine/zaehler.js" data-code="imagicoll" defer></script>
</body>
</html>
'''


ADR = '''<address>
Mario Glaser<br>
Gründelparkweg 5c<br>
08371 Glauchau%s
</address>'''
MAIL = '<a href="mailto:kontakt@imagicosmos.de">kontakt@imagicosmos.de</a>'
DACH = '<a href="https://imagicosmos.de/" rel="noopener">Imagicosmos</a>'

impressum = f'''
<h1>Impressum</h1>
<p><strong>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG) und § 18 Abs. 1 Medienstaatsvertrag (MStV)</strong></p>
{ADR % ''}
<h2>Kontakt</h2>
<p>E-Mail: {MAIL}</p>
<h2>Über diese Seite</h2>
<p>Imagicoll ist ein privates Software-Projekt. Diese Seite stellt die Android-App „Fotos sichern“ vor und bietet sie zum Laden an. Imagicoll ist ein Projekt von {DACH}, einer Sammlung von Programmen, die Fotos gestalten und präsentieren.</p>
<p>„Android“ und „Google Play“ sind Marken von Google LLC. Imagicoll steht in keiner Verbindung zu Google.</p>
<h2>Haftung für die App</h2>
<p>Die App befindet sich in der Testphase und wird kostenlos und ohne Zusage bestimmter Eigenschaften angeboten. Sie ersetzt keine eigene Datensicherung: Bitte prüfe am PC, ob deine Fotos angekommen sind, bevor du sie auf dem Handy löschst.</p>
<h2>Links zu anderen Seiten</h2>
<p>Diese Seite enthält Links zu anderen Webseiten. Für deren Inhalte sind die jeweiligen Anbieter verantwortlich. Bei Hinweisen auf rechtswidrige Inhalte entferne ich den Link umgehend.</p>
'''

datenschutz = f'''
<h1>Datenschutz</h1>
<p>Kurz gesagt: Diese Webseite setzt <strong>keine Cookies</strong>, nutzt <strong>keine Werbedienste</strong> und lädt <strong>keine Inhalte von fremden Servern</strong> (auch keine Schriften). Gezählt wird nur, wie oft die Seiten aufgerufen, die App geladen und der Verweis zum Microsoft Store angeklickt wird, mit GoatCounter und ohne Cookies (siehe unten). Es gibt kein Kontaktformular und kein Benutzerkonto.</p>
<p>Der erste Teil gilt für den Besuch dieser Webseite. Was die <strong>App</strong> „Fotos sichern“ mit Daten macht, steht im Abschnitt <a href="#app">Die App „Fotos sichern“</a>, was der <strong>Katalog am PC</strong> macht, im Abschnitt <a href="#katalog">Der Imagicoll-Katalog am PC</a>.</p>

<h2>Verantwortlich</h2>
{ADR % ('<br>' + chr(10) + 'E-Mail: ' + MAIL)}

<h2>Bereitstellung der Seite (Hosting)</h2>
<p>Diese Seite und die Datei der App werden über <strong>GitHub Pages</strong> ausgeliefert. Anbieter ist die GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf der Seite und beim Laden der App verarbeitet GitHub technisch notwendige Daten, insbesondere deine <strong>IP-Adresse</strong>, Datum und Uhrzeit, die aufgerufene Seite und Angaben zu Browser und Betriebssystem. Das ist nötig, um die Seite auszuliefern und sie gegen Angriffe zu schützen.</p>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren und funktionierenden Webseite). Dabei können Daten in die USA übermittelt werden. GitHub ist nach dem EU-US Data Privacy Framework zertifiziert; dafür besteht ein Angemessenheitsbeschluss der EU-Kommission (Art. 45 DSGVO). Mehr dazu in der <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>

<h2>Besucherzählung mit GoatCounter</h2>
<p>Um zu sehen, wie oft unsere Seiten aufgerufen, unsere App geladen und unser Verweis zum Microsoft Store angeklickt wird, nutzen wir <strong>GoatCounter</strong> (goatcounter.com), betrieben von Martin Tournoij, Irland; die Daten liegen auf Servern in Finnland und Deutschland. Bei jedem Seitenaufruf und beim Klick auf „App laden“ oder „Katalog im Microsoft Store“ sendet dein Browser an GoatCounter: die aufgerufene Seite, die Seite, von der du kommst (nur wenn sie zu einer anderen Webseite gehört, ohne Suchbegriffe), und die Größe deines Bildschirms. Aus der Anfrage ermittelt GoatCounter außerdem Browser, Betriebssystem und das ungefähre Land. Deine IP-Adresse und die vollständige Browserkennung werden nicht gespeichert (nur bis zu 8 Stunden im Arbeitsspeicher gehalten, um wiederholte Aufrufe zu erkennen). Es werden keine Cookies gesetzt, und die Angaben werden nicht mit anderen Daten zusammengeführt oder einzelnen Personen zugeordnet. Wir sehen nur Summen.</p>
<p>Wenn dein Browser „Do Not Track“ oder „Global Privacy Control“ sendet, wird nicht gezählt. Rechtsgrundlage ist unser berechtigtes Interesse an einer einfachen Reichweitenmessung (Art. 6 Abs. 1 lit. f DSGVO). Mehr dazu in der <a href="https://www.goatcounter.com/help/privacy" rel="noopener">Datenschutzerklärung von GoatCounter</a>. Die App „Fotos sichern“ selbst zählt nichts mit (siehe unten).</p>

<h2>Hell oder dunkel</h2>
<p>Wenn du oben rechts auf ☀/☾ klickst, merkt sich dein Browser deine Wahl („hell“ oder „dunkel“) im lokalen Speicher deines Geräts. Diese Angabe wird nicht übertragen, und du kannst sie jederzeit über die Einstellungen deines Browsers löschen. Sie wird nur gespeichert, weil du die Funktion ausdrücklich nutzt (§ 25 Abs. 2 Nr. 2 TDDDG).</p>

<h2>Kontakt per E-Mail</h2>
<p>Wenn du mir eine E-Mail schreibst, verwende ich deine Angaben nur, um deine Anfrage zu beantworten (Art. 6 Abs. 1 lit. b bzw. f DSGVO). Ich lösche sie, sobald sie dafür nicht mehr nötig sind und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>

<h2 id="app">Die App „Fotos sichern“</h2>
<p>Die App sichert die Fotos deines Android-Handys in den Imagicoll-Katalog auf deinem eigenen PC. <strong>Es gibt kein Konto und keinen Server von Imagicoll. Ich erhalte weder deine Fotos noch sonst eine Angabe von dir.</strong> Ins Internet nimmt die App nur Verbindung auf, um nach einer neuen Version zu sehen und um, wenn du es antippst, Modelle für „Hintergrund weg“ zu laden (siehe unten).</p>

<h3>Was übertragen wird, und wohin</h3>
<p>Die App überträgt Daten nur an den Katalog auf dem PC, mit dem du sie gekoppelt hast, über dein WLAN zu Hause:</p>
<ul>
  <li><strong>Deine Fotos</strong>, unverändert, also mit allem, was im Foto steht (Aufnahmedatum, Aufnahmeort, Kamera), dazu Dateiname, Änderungsdatum und der Name des Ordners, in dem das Foto auf dem Handy liegt (zum Beispiel „DCIM/Camera“). Am Ordner erkennt dein Katalog, ob ein Foto aus der Kamera, aus WhatsApp oder aus einer anderen App kommt.</li>
  <li><strong>Beim Koppeln</strong> den Namen, den du dem Handy gibst, und den Code, den dein PC anzeigt. Der Katalog vergibt dafür eine Kennung, mit der sich die App künftig ausweist.</li>
</ul>
<p><strong>Die Übertragung im Heimnetz ist nicht verschlüsselt.</strong> Wer in deinem eigenen WLAN mitliest, könnte Fotos und Kennung sehen. Nutze die App deshalb nur in einem WLAN, dem du vertraust.</p>

<h3>Suche nach dem Katalog</h3>
<p>Damit die Sicherung von selbst läuft, fragt die App im Hintergrund in jedem WLAN bei der gespeicherten Adresse nach, ob dort dein Katalog antwortet. Dabei schickt sie nur eine Zufallszahl, keine Fotos und nicht ihre Kennung. Erst wenn sich der Katalog damit als deiner ausgewiesen hat, schickt die App ihre Kennung und Fotos. Ist der Katalog im Heimnetz unter der gespeicherten Adresse nicht mehr zu finden, fragt die App auf dieselbe Weise die übrigen Adressen dieses Netzes ab (nur im Netz, in dem gekoppelt wurde).</p>

<h3>Frage nach einer neuen Version</h3>
<p>Höchstens einmal am Tag ruft die App die kleine Datei <code>version.json</code> von dieser Webseite ab, um zu sehen, ob es eine neuere Fassung gibt, und meldet sie dir. Dabei verarbeitet GitHub dieselben technischen Daten wie beim Aufruf dieser Seite (siehe oben „Bereitstellung der Seite“), insbesondere die IP-Adresse deines Handys. Die App sendet dabei nichts weiter, keine Fotos, keine Kennung und keine Angaben zu deinem Katalog. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse, dich auf Fehlerbehebungen hinzuweisen). Du kannst das Nachsehen in der App unter ⋮ → „Über Imagicoll“ abschalten.</p>

<h3>Erkennung von Personen und Dingen, nur auf dem Handy</h3>
<p>Die App erkennt auf deinem Handy, <strong>ob</strong> auf einem Foto Personen sind, wo Gesichter sind und welche groben Dinge zu sehen sind (zum Beispiel Hund oder Auto). <strong>Wer</strong> auf einem Foto ist, erkennt sie nicht; sie bildet keine Gesichtsmerkmale. Die Erkennung läuft vollständig auf dem Handy, mit Modellen, die in der App stecken (Google MediaPipe). <strong>Nichts davon geht ins Internet:</strong> keine Fotos, keine Ergebnisse und auch keine Nutzungszahlen der Erkennung an Google. Das Ergebnis liegt im privaten Speicher der App. Lesen dürfen es nur andere Imagicosmos-Apps auf deinem Handy, die mit demselben Schlüssel signiert sind (zum Beispiel Imagiclique und Imagicruise), andere Apps nicht. Diese Apps dürfen Imagicoll auch bitten, bestimmte Fotos sofort zu prüfen; auch dann bleibt alles auf dem Handy. Ist das Handy gekoppelt und das automatische Sichern an, prüft die App neue Fotos wenige Sekunden nach der Aufnahme, ohne Internet. <strong>Namen</strong> zeigt die App nur, wenn du in deinem Katalog am PC „Namen aufs Handy“ einschaltest (am Anfang aus). Dann holt sie bei der Sicherung über dein Heimnetz die Namen, die du dort zu Fotos dieses Handys eingetragen oder bestätigt hast, keine Gesichter und keine Gesichtsmerkmale. Andere Apps bekommen die Namen nicht. Genauso holt sie <strong>Ortsnamen</strong> nur, wenn du dort „Orte aufs Handy“ einschaltest (am Anfang aus): die Namen der Orte zu Fotos dieses Handys, auch „Zu Hause“, keine Koordinaten. Sie dienen nur dem Filter in der App; andere Apps bekommen sie nicht, Entkoppeln löscht sie.</p>

<h3>„Hintergrund weg“ beim Bearbeiten, nur auf dem Handy</h3>
<p>Die App kann beim Bearbeiten eine Person oder ein angetipptes Motiv freistellen. Gerechnet wird vollständig auf dem Handy (Google MediaPipe). <strong>Dein Foto geht dabei nicht ins Internet.</strong> Die nötigen Modelle (16 MB und 6 MB) stecken nicht in der App. Sie werden erst geladen, wenn du „Laden“ antippst, und zwar direkt von einem Server von Google (<code>storage.googleapis.com</code>). Dabei verarbeitet Google technisch notwendig die IP-Adresse deines Handys und den Zeitpunkt; dabei können Daten in die USA übertragen werden. Die App sendet nichts weiter, keine Fotos und keine Kennung. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, weil du die Funktion ausdrücklich anforderst. Danach arbeitet die Funktion ohne Internet. Die Modelle löschst du in der App unter „Einstellungen“ → „KI auf dem Handy“.</p>
<p>Das Ergebnis speichert die App als neues Foto in der Galerie (Ordner „Imagicoll“), mit der Aufnahmezeit des Originals, aber ohne Aufnahmeort.</p>

<h3>Was auf deinem Handy gespeichert wird</h3>
<p>Im privaten Speicher der App liegen: die Adresse deines PCs, die Kennung und der Name des Handys, deine Einstellungen, das Ergebnis der letzten Sicherung und eine Liste, welche Fotos schon gesichert sind (laufende Nummer, Größe und Änderungsdatum, keine Bilder), die Sterne deiner Fotos, das Ergebnis der Erkennung und, wenn eingeschaltet, die Namen aus deinem Katalog. Diese Angaben nehmen nicht an der Cloud-Sicherung des Handys teil. „Entkoppeln“ in der App löscht Adresse, Kennung, Name des Handys, die Liste der gesicherten Fotos und die Namen aus dem Katalog. Die Sterne und das Ergebnis der Erkennung bleiben dabei auf dem Handy, weil beides auch ohne Kopplung funktioniert. Alles zusammen löschst du über die Einstellungen deines Handys (Apps → Imagicoll → Speicher → Speicher löschen) oder durch Deinstallieren.</p>

<h3>Was auf deinem PC gespeichert wird</h3>
<p>Der Katalog legt die Fotos in dem Ordner ab, den du dort gewählt hast, und merkt sich den Namen des Handys und einen Fingerabdruck der Kennung. Das alles liegt auf deinem PC und wird nicht an mich übertragen.</p>

<h3>Zugriffe, um die dich dein Handy fragt</h3>
<ul>
  <li><strong>Fotos:</strong> damit die App die Fotos lesen kann. Sie löscht und ändert keine deiner Fotos; nur mit „Hintergrund weg“ legt sie auf deinen Wunsch ein neues Foto dazu.</li>
  <li><strong>Aufnahmeort der Fotos:</strong> damit der Aufnahmeort im Foto erhalten bleibt (Android entfernt ihn sonst beim Lesen). Der Standort deines Handys wird nicht abgefragt.</li>
</ul>
<p>Ohne Nachfrage nutzt die App das Netz (für die Verbindung zu deinem PC für die Frage nach einer neuen Version und, erst nach deinem Antippen, für die Modelle von „Hintergrund weg“) und darf nach einem Neustart des Handys die automatische Sicherung wieder anmelden.</p>

<h2 id="katalog">Der Imagicoll-Katalog am PC</h2>
<p>Der Katalog ist ein Programm für deinen Windows-PC (als Installationsprogramm oder aus dem Microsoft Store). Er merkt sich, wo deine Fotos auf Festplatten, Speicherkarten und NAS liegen, und zeigt sie dir im Browser an. <strong>Es gibt kein Konto und keinen Server von Imagicoll. Ich erhalte weder deine Fotos noch deine Angaben, und der Katalog zählt nichts mit.</strong></p>

<h3>Was auf deinem PC gespeichert wird</h3>
<p>Im Ordner <code>Imagicoll</code> in deinem Benutzerordner liegen die Datenbank des Katalogs (wo welches Foto liegt, Aufnahmedatum und Aufnahmeort aus dem Foto, woher es kommt und in welchem Ordner es auf dem Handy liegt, deine Sterne, Ereignisse, Orte und Namen von Personen, die du vergibst, und das Ergebnis der Erkennung), kleine Vorschaubilder, deine Einstellungen und, wenn du OneDrive verbindest, die Anmeldung dafür. Deine Fotos selbst bleiben, wo sie sind, und werden nicht verändert. Der Ordner bleibt auch nach dem Deinstallieren erhalten, damit deine Angaben nicht verloren gehen; du kannst ihn jederzeit selbst löschen.</p>

<h3>Wer den Katalog erreicht</h3>
<p>Die Oberfläche ist in der Voreinstellung nur von deinem eigenen PC aus erreichbar. Nur wenn du in den Einstellungen ein Verwalter-Passwort einrichtest und den Zugang <strong>„Im Heimnetz“</strong> wählst, können auch andere Geräte in deinem Heimnetz den Katalog öffnen, und zwar nur nach Anmeldung mit diesem Passwort. Gespeichert wird dafür im Datenordner nur ein nicht umkehrbarer Hash des Passworts und der Anmeldungen. Nur wenn du den <strong>Handy-Empfang</strong> einschaltest, nimmt der Katalog im Heimnetz Fotos von Handys an, die du mit einem Code gekoppelt hast (siehe oben bei der App). Nur wenn du dort <strong>„Namen aufs Handy“</strong> einschaltest, gibt er jedem dieser Handys die Namen der Personen auf den Fotos, die es selbst geschickt hat. Beides bleibt in deinem Netz. Nur wenn du <strong>„Imagichron und Imagicruise dürfen lesen“</strong> einschaltest, holen sich die Studios dieser beiden Programme auf demselben PC Fotos, Datum, Ort, Ereignis, Sterne und Personennamen aus dem Katalog; Gesichter gibt der Katalog nie weiter. Im Original eines Fotos kann der Aufnahmeort stecken; beide Programme entfernen ihn beim Veröffentlichen.</p>

<h3>Verbindungen ins Internet, nur wenn du sie auslöst</h3>
<p>Von sich aus nimmt der Katalog keine Verbindung ins Internet auf; er sieht auch nicht selbst nach Updates (das macht der Microsoft Store). Ins Internet geht er nur bei diesen Funktionen, und erst wenn du sie benutzt:</p>
<ul>
  <li><strong>Ortsnamen:</strong> Einmal lädt der Katalog die freie Ortsliste von GeoNames (download.geonames.org) herunter. Die Ortsnamen werden danach auf deinem PC aus den Koordinaten ermittelt; es werden keine Koordinaten deiner Fotos verschickt.</li>
  <li><strong>Erkennung von Gesichtern und Motiven:</strong> Einmal lädt der Katalog die Modelle dafür herunter (von GitHub, Hugging Face und dem Dienst jsDelivr). Die Erkennung selbst läuft danach auf deinem PC; <strong>keine Fotos und keine Ergebnisse gehen an eine KI im Internet.</strong></li>
  <li><strong>OneDrive:</strong> Wenn du dein OneDrive verbindest, meldest du dich bei Microsoft an, und der Katalog liest die Liste deiner Fotos und die Fotos selbst über die Schnittstelle von Microsoft (nur lesen, Recht „Files.Read“). Dabei gelten die Datenschutzbestimmungen von Microsoft. Trennen kannst du die Verbindung jederzeit im Katalog.</li>
  <li><strong>Karte:</strong> Ein Klick auf „Auf der Karte“ öffnet OpenStreetMap in deinem Browser; dabei gehen die Koordinaten dieses Fotos an OpenStreetMap.</li>
  <li><strong>Diktieren:</strong> Felder für Orte und Ereignisse haben einen Knopf „Diktieren“ (ebenso im Web-Album die Felder für Texte und Titel). Nur wenn du ihn antippst, und erst nach einer einmaligen Rückfrage, nimmt die Spracherkennung deines Browsers bzw. deines Handys das Gesprochene über das Mikrofon auf. Der Anbieter dieser Spracherkennung (bei Chrome Google, bei Edge Microsoft, am Handy meist Google) verarbeitet die Aufnahme, um sie in Text zu verwandeln; dabei gelten seine Datenschutzbestimmungen. Imagicoll bekommt nur den fertigen Text und speichert keine Aufnahme. Fotos und andere Angaben gehen dabei nicht mit.</li>
</ul>
<p>Bei diesen Abrufen sieht der jeweilige Anbieter, wie beim Aufruf jeder Webseite, die IP-Adresse deines PCs. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b bzw. f DSGVO (du nutzt die Funktion ausdrücklich).</p>

<h2 id="webalbum">Das Web-Album</h2>
<p>Das Web-Album richtet ein, wer es betreibt, auf dem eigenen Webspace; ich erhalte davon nichts. <strong>Fotos mit Personen:</strong> Bevor Fotos ins Album, auf die Fotowand oder auf die öffentliche Startseite kommen, prüft dein Browser, ob Personen darauf zu sehen sind. Geprüft wird nur, ob Personen zu sehen sind, nie wer; es entstehen keine Gesichtsmerkmale. Dafür lädt der Browser MediaPipe und zwei Modelle von Google von derselben Seite (nicht von Google). <strong>Die Prüfung läuft nur im Browser, kein Foto und kein Ergebnis gehen dafür an Dritte.</strong> Gespeichert wird nur, für welches Foto jemand bestätigt hat, dass die Personen einverstanden sind (mit Datum), und ob Gesichter weichgezeichnet wurden, verschlüsselt im Katalog des Albums bzw. im Beitrag der Fotowand.</p>

<h2>Deine Rechte</h2>
<p>Du hast das Recht auf</p>
<ul>
  <li>Auskunft über die gespeicherten Daten (Art. 15 DSGVO),</li>
  <li>Berichtigung (Art. 16), Löschung (Art. 17) und Einschränkung der Verarbeitung (Art. 18),</li>
  <li>Datenübertragbarkeit (Art. 20) und Widerspruch gegen die Verarbeitung (Art. 21),</li>
  <li>Beschwerde bei einer Datenschutz-Aufsichtsbehörde (Art. 77), zum Beispiel der deines Wohnorts.</li>
</ul>
<p>Für Anfragen genügt eine E-Mail an die oben genannte Adresse.</p>

<p class="leise" style="margin-top:40px">Stand: Januar 2027</p>
'''

nf = f'''
<h1>Seite nicht gefunden</h1>
<p>Diese Seite gibt es leider nicht (mehr). Vielleicht hilft der Weg zurück zur Startseite.</p>
<p style="margin-top:28px"><a class="knopf" href="{WURZEL}">Zur Startseite</a></p>
'''

# Neuigkeiten: Rahmen hier, die Einträge setzt tools/webseite_veroeffentlichen.py beim Veröffentlichen ein (aus der App,
# die hochgeladen wird; Baustein neuigkeiten, Befehl „html“). So passen Seite und App immer zusammen.
neuigkeiten = '''
<h1>Neuigkeiten</h1>
<p>Hier steht, was in jeder Fassung der App „Fotos sichern“ dazugekommen ist – das Neueste oben. Dieselbe Liste findest du in der App im Menü ⋮ unter „Neuigkeiten“.</p>
<p><a class="knopf" href="index.html#app">Neueste Fassung laden</a></p>
<!-- @@NEUIGKEITEN@@ -->
<p class="leise" style="margin-top:40px">Kleinere Umbauten ohne sichtbare Wirkung stehen hier nicht.</p>
'''


def w(p, s):
    io.open('webseite/' + p, 'w', encoding='utf-8', newline='\n').write(s)


w('impressum.html', seite('Impressum', impressum))
w('datenschutz.html', seite('Datenschutz', datenschutz))
w('neuigkeiten.html', seite('Neuigkeiten', neuigkeiten, robots='index',
  beschreibung='Was in jeder Fassung der App „Fotos sichern“ von Imagicoll neu ist: neue Funktionen, Verbesserungen und behobene Fehler.'))
w('404.html', seite('Seite nicht gefunden', nf, WURZEL))
w('robots.txt', f'''# Imagicoll - reine Informationsseite ohne private Inhalte.
# Alle Suchmaschinen und KI-Dienste duerfen lesen (wie bei imagichron.de, entschieden 11.11.2026).

User-agent: *
Allow: /

Sitemap: {ADRESSE}sitemap.xml
''')
w('sitemap.xml', f'''<?xml version="1.0" encoding="UTF-8"?>
<!-- Nur Seiten, die in Suchmaschinen erscheinen sollen (Rechtstexte haben „noindex“). Bei Änderungen lastmod anpassen. -->
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{ADRESSE}</loc><lastmod>2026-11-17</lastmod></url>
  <url><loc>{ADRESSE}neuigkeiten.html</loc></url>
</urlset>
''')
w('llms.txt', f'''# Imagicoll – App „Fotos sichern“

> „Fotos sichern“ ist eine Android-App von Imagicoll. Sie sichert die Fotos des Handys über das WLAN zu Hause in den Imagicoll-Katalog auf dem eigenen Windows-PC, auf Wunsch von selbst. Sprache: Deutsch.

Wichtige Fakten:

- **Braucht den Imagicoll-Katalog** auf einem Windows-PC im selben WLAN. Den Katalog gibt es kostenlos im [Microsoft Store](https://apps.microsoft.com/detail/9NQBX97CJLFM?hl=de-DE); zuerst den Katalog am PC installieren, dann die App aufs Handy laden. Ohne ihn kann die App nichts sichern.
- **Nur im Heimnetz:** Die App spricht nur mit dem eigenen PC. Kein Server von Imagicoll, keine Cloud, kein Konto, keine Nutzungsstatistik. Ins Internet geht nur einmal am Tag die Frage nach einer neuen Version (abschaltbar).
- **Im Original:** Fotos kommen unverändert an, mit Aufnahmedatum und Aufnahmeort.
- **Von selbst:** Android startet die Sicherung etwa alle 15 Minuten im WLAN und kurz nach jedem neuen Foto; die App muss nicht offen sein.
- **Nichts doppelt:** App und Katalog merken sich, was gesichert ist.
- **Koppeln** einmal je Handy über einen QR-Code, den der Katalog am PC zeigt.
- **Nur lesen:** Die App löscht und ändert auf dem Handy nichts.
- **Noch nicht:** Videos, iPhone, Play Store. Die Übertragung im Heimnetz ist nicht verschlüsselt.
- **System:** Android 10 oder neuer. Die App wird als Datei (APK) von der Seite geladen.
- **Kosten:** derzeit kostenlos.
- **Stand:** Testphase (Dezember 2026).

## Seiten

- [Startseite]({ADRESSE}): Wozu, Ablauf, Datenschutz, App laden, Fragen
- [Neuigkeiten]({ADRESSE}neuigkeiten.html): was in jeder Fassung der App neu ist
- [Datenschutz]({ADRESSE}datenschutz.html): Webseite und App

## Verwandt

- [Imagicosmos](https://imagicosmos.de/): das Dach über Imagicoll und seinen Geschwistern
- [Imagiclique](https://imagiclique.de/): Status-Bilder für WhatsApp aus eigenen Fotos
- [Imagichron](https://imagichron.de/): persönliche Bilder-Zeitreisen (Windows-Programm) aus derselben Familie
''')
w('_config.yml', '''# GitHub Pages (Jekyll): Die Seite besteht aus fertigen Dateien, Jekyll kopiert sie nur.
# Interne Dateien werden nicht mit veröffentlicht.
exclude:
  - README.md
  - werkzeuge
''')
print('ok')
