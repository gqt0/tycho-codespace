# Tycho in Python, in a Codespace

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/gqt0/tycho-codespaces)

No Python on your computer? This repository gives you a ready workspace in the browser for the Wndsn mini-courses on [Tycho](https://tycho.wndsn.com/) in Python. A GitHub account is all you need. The Codespace comes with Python 3.12 and the package [`wndsn-tycho`](https://pypi.org/project/wndsn-tycho/) installed.

> **Note (November 2026):** Tycho does not answer requests from Codespaces at the moment. The web host's bot protection stops requests from cloud addresses, so `check.py` ends with "HTTP 403". Until this is fixed, please use Python on a computer of your own for the courses.

*Deutsch: siehe unten.*

## Start

1. Click **Open in GitHub Codespaces** above, then **Create codespace**. The first start takes a minute or two, while the package is installed.
2. In the terminal at the bottom, check that everything works:

   ```bash
   python check.py
   ```

   It sends one request to Tycho and prints the distance of a mast of 4.5 m that appears at 2°: 128.86 m.
3. For each code example of the course, make a new file (**File → New File**, then save it with the name from the course, such as `l1_range.py`), type or paste the code, and run it:

   ```bash
   python l1_range.py
   ```

## Good to know

- Your files stay in your Codespace. And so does the answer cache that the courses create (the folder `tycho-cache`).
- A Codespace needs a network. The courses' offline mode still works here, since it only reads the cache. But to work out readings in the field without a network, download the cache folder (right-click it in the file list, then **Download**) and use it on a computer with Python.
- Codespaces use the free monthly allowance of your GitHub account. A Codespace stops by itself when you leave it alone; GitHub deletes Codespaces you haven't used for a while, so download what you want to keep.
- Tycho needs no key and no account. Send at most one request per second; the package keeps this rule for you. Every parameter and field is described on the page [API & Python](https://tycho.wndsn.com/api/).

---

## Deutsch: Tycho in Python, in einem Codespace

Kein Python auf Ihrem Rechner? Dieses Repository gibt Ihnen eine fertige Arbeitsumgebung im Browser für die Wndsn-Minikurse zu [Tycho](https://tycho.wndsn.com/) in Python. Sie brauchen nur ein GitHub-Konto. Der Codespace bringt Python 3.12 und das Paket [`wndsn-tycho`](https://pypi.org/project/wndsn-tycho/) schon mit.

> **Hinweis (November 2026):** Tycho beantwortet zurzeit keine Anfragen aus Codespaces. Der Bot-Schutz des Webhosters hält Anfragen von Cloud-Adressen auf, daher endet `check.py` mit „HTTP 403“. Bis das behoben ist, nutzen Sie für die Kurse bitte Python auf einem eigenen Rechner.

### Start

1. Klicken Sie oben auf **Open in GitHub Codespaces**, dann auf **Create codespace**. Der erste Start dauert ein bis zwei Minuten, während das Paket installiert wird.
2. Prüfen Sie im Terminal unten, ob alles funktioniert:

   ```bash
   python check.py
   ```

   Das Programm stellt Tycho eine Anfrage und gibt die Entfernung eines Masts von 4,5 m aus, der unter 2° erscheint: 128,86 m.
3. Legen Sie für jedes Codebeispiel des Kurses eine neue Datei an (**File → New File**, dann unter dem Namen aus dem Kurs speichern, etwa `l1_range.py`), tippen oder fügen Sie den Code ein und führen Sie ihn aus:

   ```bash
   python l1_range.py
   ```

### Gut zu wissen

- Ihre Dateien bleiben in Ihrem Codespace. Ebenso der Antwort-Cache, den die Kurse anlegen (der Ordner `tycho-cache`).
- Ein Codespace braucht ein Netz. Der Offline-Modus der Kurse funktioniert hier trotzdem, denn er liest nur den Cache. Um Messungen im Gelände ohne Netz auszuwerten, laden Sie den Cache-Ordner herunter (Rechtsklick in der Dateiliste, dann **Download**) und nutzen ihn auf einem Rechner mit Python.
- Codespaces zählen auf das freie Monatskontingent Ihres GitHub-Kontos. Ein Codespace hält von selbst an, wenn Sie ihn nicht benutzen; GitHub löscht Codespaces, die eine Weile ungenutzt waren. Laden Sie also herunter, was Sie behalten möchten.
- Tycho braucht weder Schlüssel noch Konto. Senden Sie höchstens eine Anfrage pro Sekunde; das Paket hält diese Regel für Sie ein. Jeden Parameter und jedes Feld beschreibt die Seite [API & Python](https://tycho.wndsn.com/api/).
