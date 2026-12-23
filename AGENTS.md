# java-base-images

## Arbeitsweise

Arbeite in kleinen, überprüfbaren Schritten. Lies README und bestehende CI vor Änderungen. Prüfe git status und erhalte fremde Arbeit. Nutze lokale Themenbranches. Keine Force-Pushes, Releases, Registry-Pushes, externen PRs oder Deployments ohne passenden Auftrag. Halte Änderungen am Build getrennt von fachlichen Anpassungen. Verwende die vorhandene Sprache für Code und Dokumentation. Bevorzuge einfache, direkt ausführbare Befehle.

## Repository-Vertrag

Vier generische Bases in java-builder/, java-runtime/, graalvm-builder/ und native-runtime/. Standardbranch main. Keine fachlichen Abhängigkeiten. Tests unter tests/ mit minimaler Java-Probe. Gradle und Maven kommen über die Wrapper der Verbraucher. Pinne Upstream-Digests mit nachvollziehbarem Tag. Prüfe beim Upgrade Java-Patchstand, native-image, libc, Plattformen und tatsächlich gestartete Runtime. Eine neue Base-Version ersetzt kein bereits ausgeliefertes Anwendungsimage.

## Vor Abschluss

- Prüfe Builds und Tests der betroffenen Varianten. Dokumentiere ausgeführte Befehle, Architektur, Ergebnisse und jede ausgelassene Prüfung.
- Prüfe Runtime mit beliebiger UID, GID 0 und schreibgeschütztem Root-Dateisystem. Schreibrechte gezielt vergeben. Keine Secrets in Layern, Build-Argumenten oder Testdaten.
- Kontrolliere Git-Diff, CI-Berechtigungen, Tag-Ziele, SBOM-Zuordnung und Rollback. Bei Release-Änderungen auch den PR-Pfad ohne Credentials prüfen.
- Führe ein gesondertes Review mit konkreten Gegenproben durch. Dokumentiere verbleibende Risiken und stelle keine ungeprüfte Freigabe aus.

## Release

Publikation nur per manuellem Release-Workflow auf geprüftem main. PRs und normale Pushes bleiben ohne Registry-Schreibzugriff. Feste SHA-Tags nie ersetzen. Erst nach Tests aller vier Kandidaten die Linientags aktualisieren und die Registry-Digests erneut kontrollieren. Kein latest.

## Wiederverwendbare Skills

Pflege die fünf SOGIS-Skills unter .agents/skills/ zusammen mit den geprüften Verfahren. Prüfe bei Änderungen an Toolchains, Releasevertrag oder CI die betroffenen Beispiele und Transferfälle. Halte Projektdetails in der jeweiligen README. Die Skills erteilen keine Berechtigungen für externe Aktionen.

## Toolchain-Vertrag für den Piloten

JVM mit Red Hat OpenJDK 25, Native mit GraalVM Community Edition 25.6.5.1 (25i6), JDK 25.0.5.1, Oracle Linux 9, dynamische glibc-Bindung. Keine automatische JDK-Auswahl oder Downloads durch Gradle. Prüfe die tatsächlich verwendeten Werkzeuge gegen die freigegebene Builder-Herkunft. Halte den Vertrag und die Positiv- und Negativtests im Repository nachvollziehbar. Der externe Auftragsordner ist keine Build-Abhängigkeit.

## Maven-Zugriff

Für Deployments ausschliesslich SOGEO_MAVEN_USERNAME und SOGEO_MAVEN_PASSWORD verwenden. Releases nach https://jars.sogeo.services/releases und Versionen mit -SNAPSHOT nach https://jars.sogeo.services/snapshots publizieren. Für den Bezug von Maven Central und weiteren gespiegelt verfügbaren Quellen ausschliesslich https://jars.sogeo.services/maven-all mit SOGEO_MAVEN_MIRROR_USERNAME und SOGEO_MAVEN_MIRROR_PASSWORD verwenden. Nur java-platform publiziert die BOM. P6.1 bleibt strikt lokal.
