# CyberIA Command Center

Plateforme défensive d'assistance SOC, construite en Python, **offline-first** et orientée portfolio.

Objectif long terme : un ensemble d'outils de triage et d'investigation (analyse d'IOC, analyse de
phishing, aide aux requêtes SIEM, reporting, forensics, sécurité des LLM), développés par petits
sprints **finis, testés et documentés**.

> **Statut : Sprint 0 — fondation.**
> Le projet expose un CLI minimal, une configuration par variables d'environnement, des logs
> structurés, des tests unitaires et une CI. Les modules métier arrivent sprint par sprint
> (voir [ROADMAP.md](ROADMAP.md)).

## Principes

- **Défensif et légal uniquement** — voir [SECURITY.md](SECURITY.md) et
  [LAB_SAFETY_RULES.md](LAB_SAFETY_RULES.md).
- **Offline-first** — aucune API externe n'est nécessaire au fonctionnement.
- **Petit mais fini** — chaque module livré est utilisable seul, testé et documenté.
- **Explicable** — à partir du Sprint 1, tout score ou verdict est justifié signal par signal.
  Pas de chiffre magique.

## Installation

Prérequis : Python 3.12 ou supérieur.

```bash
git clone <url-du-repo>
cd cyberia-command-center
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## Usage

```bash
cyberia --help
cyberia version
cyberia version --json
```

Exemple :

```text
$ cyberia version
CyberIA Command Center v0.1.0 (offline)
```

## Qualité

```bash
pytest                 # tests unitaires
ruff check .           # lint (inclut les règles sécurité flake8-bandit)
ruff format --check .  # vérification du formatage
```

La CI GitHub Actions ([.github/workflows/ci.yml](.github/workflows/ci.yml)) rejoue ces trois
vérifications à chaque push et pull request.

## Structure

```text
cyberia-command-center/
├── README.md               # ce fichier
├── CLAUDE.md               # règles pour l'assistant IA du projet
├── ROADMAP.md              # roadmap légère, backlog just-in-time
├── SECURITY.md             # périmètre légal et engagements de sécurité
├── LAB_SAFETY_RULES.md     # règles du lab
├── LICENSE                 # licence MIT
├── pyproject.toml          # packaging, dépendances, ruff, pytest
├── .env.example            # configuration locale d'exemple (aucun secret)
├── src/cyberia_core/       # package Python unique
│   ├── cli.py              # CLI Typer (point d'entrée `cyberia`)
│   ├── config.py           # settings Pydantic (variables d'environnement)
│   ├── logging_setup.py    # logs structurés vers stderr
│   └── models.py           # modèles de données partagés
├── tests/                  # tests pytest
└── .github/workflows/      # CI (lint + format + tests)
```

## Configuration

Copier `.env.example` vers `.env` (ignoré par git) et ajuster si besoin. Aucune variable n'est
obligatoire. Aucun secret n'est jamais écrit dans le code ni commité.

## Contributions

Toute contribution — humaine ou assistée par IA — doit respecter [SECURITY.md](SECURITY.md),
[LAB_SAFETY_RULES.md](LAB_SAFETY_RULES.md) et [CLAUDE.md](CLAUDE.md).
