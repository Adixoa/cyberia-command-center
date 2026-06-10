# LAB_SAFETY_RULES.md — Règles de sécurité du laboratoire

Ces règles s'appliquent à tous les exercices, présents et futurs, menés avec ou autour de
ce projet. Elles complètent [SECURITY.md](SECURITY.md).

1. Tout exercice se déroule dans un environnement **local et isolé** (machines virtuelles,
   réseau host-only ou segment dédié et cloisonné).
2. Aucune machine volontairement vulnérable n'est exposée à Internet, même temporairement.
3. Aucun test, scan ou interaction avec un système tiers sans autorisation écrite préalable.
4. Les IOC réels (URL, domaines, adresses IP, hashes) sont toujours manipulés **defangés**
   (`hxxps://`, `exemple[.]com`) et ne sont jamais ouverts hors d'une VM d'analyse dédiée.
5. Aucun échantillon de malware réel n'entre dans le périmètre du projet avant le module
   forensics/malware, et alors uniquement dans une VM dédiée, isolée du réseau, avec
   snapshot préalable.
6. Snapshot avant toute manipulation risquée ; restauration systématique après l'exercice.
7. Les données utilisées dans le projet sont synthétiques, anonymisées ou issues des
   plages de documentation (RFC 2606, RFC 5737).
8. Les secrets ne sont jamais commités : variables d'environnement uniquement, fichier
   `.env` ignoré par git.
9. Toute fonctionnalité sensible doit documenter ses limites (« safety boundaries ») dans
   la documentation de son module.
10. En cas de doute sur la légalité ou l'innocuité d'une manipulation : on ne la fait pas,
    et on documente la question avant de continuer.
