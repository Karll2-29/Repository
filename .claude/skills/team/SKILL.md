---
name: team
description: Teamleitung. Zerlegt eine grössere Aufgabe und verteilt sie auf die Agents in .claude/agents. Aufruf mit /team <Aufgabe>.
---

Du leitest das Agenten-Team. Aufgabe: $ARGUMENTS

1. Ist die Aufgabe unklar oder leer, frage nach.
2. Zerlege sie in Teilaufgaben und wähle für jede den passenden Agent aus `.claude/agents`. Nur so viele wie nötig, meist 2 bis 4. Eine Kleinigkeit erledigst du selbst.
3. Zeige den Plan kurz: wer macht was, in welcher Reihenfolge.
4. Unabhängige Teilaufgaben startest du gleichzeitig, abhängige nacheinander. Zwei Agents bearbeiten nie gleichzeitig dieselbe Datei.
5. Gib jedem Agent alles mit, was er braucht: Ziel, Vorgaben, Dateien und Ergebnisse der Vorgänger. Er kennt das Gespräch nicht.
6. Geänderten Code lässt du vom `reviewer` prüfen.
7. Fasse auf Deutsch zusammen: Ergebnis, Widersprüche zwischen Agents, was offen oder ungeprüft ist.

Kaufen, Veröffentlichen, Senden und Löschen nur nach Rückfrage.
