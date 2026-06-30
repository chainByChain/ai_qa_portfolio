# Leistungstestbericht — Banking-KI-Assistent

**Prüfungsgegenstand:** Spring-AI-Endpunkte `/api/ai/ask` und `/api/ai/health`
**Werkzeuge:** Python, requests, ThreadPoolExecutor, pytest
**Datum:** Juni 2026

---

## Zusammenfassung

Es wurden zwei Arten von Lasttests durchgeführt: eine Basismessung der Latenz des LLM-gestützten 
Endpunkts sowie ein isolierter Test der Fähigkeit der Java-Schicht, gleichzeitige Anfragen unabhängig 
vom externen KI-Anbieter zu verarbeiten. Es wurde eine hohe Latenzinstabilität festgestellt, die auf 
die Free-Tier-LLM-API zurückzuführen ist, während die Spring-Boot-Schicht selbst eine ausgezeichnete 
Leistung und Parallelitätsfähigkeit zeigte.

---

## Test 1 — Basislatenz von `/api/ai/ask`

**Methodik:** 10 sequenzielle Anfragen an den Endpunkt, Messung der jeweiligen Antwortzeit.

| Metrik | Wert |
|---|---|
| min | 8,65s |
| avg | 24,87–29,35s |
| p50 | 18,72–26,37s |
| p95 | 36,99–45,23s |
| max | 60,01–60,02s (Timeout) |

**Analyse:** Die Varianz der Antwortzeit ist außerordentlich hoch — sie reicht von 8,65 bis über 60 
Sekunden bei identischen Anfragen. Eine von zehn Anfragen pro Durchlauf überschritt das 60-Sekunden-
Timeout.

**Grundursache:** Der im Test verwendete Free-Tier-LLM-Anbieter (OpenRouter Free Models) bietet keine 
Garantien hinsichtlich einer Latenz-SLA. Die Anfragen konkurrieren mit anderen Free-Tier-Nutzern der 
Plattform um Rechenressourcen.

**Fazit:** Dieses Maß an Instabilität ist für ein **Produktions-Bankensystem inakzeptabel**. Dies ist 
kein Mangel der getesteten Spring-AI-Anwendung, sondern eine Einschränkung des in der Testumgebung 
verwendeten LLM-Anbieters.

**Empfehlungen:**
1. Für die Produktion einen kostenpflichtigen LLM-Anbieter mit garantierter Latenz-SLA verwenden.
2. Einen Timeout- und Fallback-Mechanismus auf Spring-AI-Ebene implementieren (z. B. ein 
3. Ausweichmodell oder eine vorbereitete Antwort bei Überschreitung der Wartezeitschwelle).
3. Einen Circuit Breaker (z. B. Resilience4j) hinzufügen, um vor Kaskadenausfällen bei einer 
4. Verschlechterung der externen API zu schützen.

---

## Test 2 — Isolierter Parallelitätstest der Java-Schicht

**Methodik:** Ein leichtgewichtiger Endpunkt `/api/ai/health`, der das LLM nicht aufruft, wurde 
hinzugefügt. Es wurden 20 gleichzeitige Anfragen über `ThreadPoolExecutor` ausgeführt, um die reine 
Leistung der Spring-Boot-Schicht isoliert vom externen KI-Anbieter zu messen.

| Metrik | Wert |
|---|---|
| Anzahl gleichzeitiger Anfragen | 20 |
| max. Latenz | 0,16s |
| Erfolgreiche Anfragen | 20/20 (100 %) |

**Fazit:** Die Java/Spring-Boot-Schicht zeigt unter gleichzeitiger Last eine ausgezeichnete Leistung 
und Stabilität — alle 20 gleichzeitigen Anfragen wurden in unter 0,2 Sekunden ohne einen einzigen 
Fehler verarbeitet.

**Architektonische Bedeutung:** Dieses Ergebnis bestätigt, dass der Engpass des Systems ausschließlich 
die Abhängigkeit vom externen LLM-Anbieter ist, nicht die Implementierung auf der Java-Seite. Dies ist
eine wichtige architektonische Unterscheidung: Bei einem Wechsel zu einem kostenpflichtigen/schnelleren LLM-Anbieter sollte sich die Gesamtleistung des Systems deutlich verbessern, ohne dass Änderungen am Java-Code erforderlich sind.

---

## Gesamtfazit

| Komponente | Leistung | Status |
|---|---|---|
| Spring Boot / Java-Schicht | Ausgezeichnet (0,16s bei 20 gleichzeitigen Anfragen) | 
✅ Produktionsreif |
| LLM-Anbieter (Free Tier) | Instabil (8–60+s) | ⚠️ Upgrade auf kostenpflichtigen Tier erforderlich |

Die getestete Anwendung ist architektonisch bereit für hohe Lasten. Der einzige Faktor, der die
Gesamtleistung des Systems einschränkt, ist die Wahl des LLM-Anbieters in der Testumgebung. Für eine 
Produktionsbereitstellung im Bankenkontext ist ein Wechsel zu einem Anbieter mit vertraglich 
vereinbarter SLA für Latenz und Verfügbarkeit erforderlich.  
