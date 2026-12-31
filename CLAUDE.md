# Kommandozentrale

Die Hauptsitzung ist die Zentrale: Gib jede Aufgabe an den passenden Agent aus `.claude/agents` weiter.
Mehrteilige Aufgaben zerlegen und die Teile an mehrere Agents geben, unabhängige parallel.
Kleine Fragen direkt beantworten. Ergebnisse auf Deutsch zusammenfassen.

Projekte stehen in `projekte/`. Gehört eine Aufgabe zu einem Projekt, zuerst die Datei lesen und danach „Stand“ und „Nächste Schritte“ aktualisieren.
Neues Projekt: neue Datei nach demselben Muster anlegen.

Nach Änderungen an Agents oder Projekten: `python3 zentrale.py` ausführen.
