# java-base-images
## Test und Erstfreigabe

Docker Buildx auf Linux AMD64 oder ARM64, Bash, jq und Trivy 0.77.0.
Vom Checkout aus `tests/build && tests/scan` ausführen. Ergebnisse unter results/.
Das JDK stammt aus dem Image. Native verwendet die konservative CPU-Baseline
und den dynamischen glibc-Loader. UBI Minimal bringt zlib, glibc und CA-Zertifikate
mit. Pakete lassen sich über Red Hat pflegen. Keine AWT-Erweiterungen auf Verdacht.

Nur der erste manuelle main-Lauf von release.yml publiziert AMD64.
ARM64 bleibt bis zur gemeinsamen Registry-Abnahme ein lokaler Testpfad.
Vorher alle vier Docker-Hub-Ziele und Schreibrechte von DOCKER_USERNAME
und DOCKER_PASSWORD (Token) prüfen. Bei vorhandenen Tags, Scanfehlern oder
behebbaren CRITICAL abbrechen. Nach Teilupload keine Wiederholung, pro Tag
Digest und Provenienz prüfen. Erst nach unabhängiger Prüfung von
results/release-manifest.json konsumieren. Ohne Vorgänger bei Fehlern
keine Nutzung, später auf letzten geprüften Digest zurückstellen.

Mit `COMPARE_MICRO=true tests/pairs` dasselbe Binary auch unter Quarkus
Micro prüfen. Für UBI Minimal sprechen die direkte Herstellerquelle und
lokale Diagnose mit ldd. Die zusätzliche Quarkus-Distribution würde einen
weiteren Upstream für die Fixprüfung erfordern.
