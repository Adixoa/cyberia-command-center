# ROADMAP — CyberIA Command Center

Principe : **backlog just-in-time**. Seul le sprint en cours est détaillé en issues GitHub.
Les modules futurs tiennent en une ligne et ne sont planifiés en détail qu'au démarrage
de leur sprint.

| Sprint | Module | Objectif (une ligne) | Statut |
|--------|--------|----------------------|--------|
| 0 | Core Platform | Repo minimal : CLI, config, logging, tests, CI, docs | ✅ Livré |
| 1 | IOC Analyzer | Analyse offline IP / domaine / URL / hash, scoring explicable | ⏭️ Prochain |
| 2 | Phishing Analyzer | Parsing `.eml`, en-têtes, SPF/DKIM/DMARC, extraction d'URL | Non planifié |
| 3 | SOC Report Generator | Rapports d'incident standardisés | Non planifié |
| 4 | MITRE ATT&CK Mapper | Mapping signaux → techniques | Non planifié |
| 5 | Query Helper | Aide aux requêtes SPL (Splunk) et KQL (Sentinel) | Non planifié |
| 6 | RAG Knowledge Base | Corpus en sources libres (MITRE, NIST, CISA, notes personnelles) | Non planifié |
| 7 | DevSecOps Report Parser | Trivy / ZAP / SonarQube → rapport unifié | Non planifié |
| 8 | Forensics Workbench | Templates Volatility, timelines, artefacts Windows | Non planifié |
| 9 | LLM Security Lab | OWASP LLM Top 10, garde-fous, évaluations (lab local) | Non planifié |
| 10 | Purple Team Capstone | Scénario complet : simulation → détection → rapport | Non planifié |

Règles de gestion :

- Aucun dossier ni fichier n'est créé pour un module tant que son sprint n'a pas démarré.
- Un sprint n'est « livré » que lorsque sa definition of done est entièrement vérifiée
  (tests, lint, documentation, exemple d'usage).
- Tout changement de périmètre passe par une mise à jour de ce fichier.
