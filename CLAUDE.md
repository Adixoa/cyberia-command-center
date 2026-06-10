# CLAUDE.md — Règles projet pour l'assistant IA

## Contexte

CyberIA Command Center est une plateforme **défensive** d'assistance SOC, offline-first,
construite par petits sprints finis. Le Sprint 0 (fondation : CLI, config, logging, tests, CI,
documentation) est livré. Les modules métier sont ajoutés un par un, sprint par sprint.

## Commandes utiles

- Installation : `pip install -e ".[dev]"`
- Tests : `pytest`
- Lint : `ruff check .`
- Formatage : `ruff format .` (vérification : `ruff format --check .`)
- CLI : `cyberia --help`

## Règles absolues (non négociables)

1. Projet strictement **défensif et légal** : détection, triage, investigation, reporting,
   durcissement, lab contrôlé.
2. Jamais d'attaque, de scan ou d'interaction non autorisée contre un système tiers.
3. Jamais de malware opérationnel, de code destructeur ou de mécanisme furtif.
4. Toute simulation sensible doit être locale, inoffensive et documentée
   (voir LAB_SAFETY_RULES.md).
5. Aucun secret en dur : configuration exclusivement par variables d'environnement.
6. Aucune dépendance ou appel réseau qui ne soit pas strictement nécessaire et validé.
7. **Ne jamais créer de dossiers, fichiers ou modules pour des fonctionnalités futures
   non démarrées.** Un fichier n'existe que s'il est utile maintenant.
8. Petit, fini et testé vaut mieux que grand et prévu.

## Standards de code

- Python 3.12+, type hints sur toutes les signatures.
- Pydantic v2 pour les modèles de données et la configuration.
- Typer en style `Annotated` pour le CLI.
- Tout nouveau comportement est couvert par des tests pytest.
- `ruff check` et `ruff format` doivent passer avant tout commit.
- Sortie machine (JSON) sur stdout, logs sur stderr.
- Erreurs gérées proprement : message clair, jamais de stacktrace brute pour l'utilisateur.

## Workflow attendu pour chaque tâche

1. Lire l'issue et reformuler l'objectif.
2. Proposer un plan court et la liste des fichiers impactés.
3. Implémenter par petits lots.
4. Écrire ou mettre à jour les tests.
5. Mettre à jour la documentation concernée (README, ROADMAP, docs du module).
6. Résumer les changements et proposer les prochaines étapes.

## Definition of done

Tests verts, lint et formatage propres, documentation à jour, exemple d'usage fourni,
aucune fonctionnalité offensive, aucun secret, aucune dépendance inutile.
