# SECURITY.md — Périmètre légal et engagements de sécurité

## Intention du projet

CyberIA Command Center est un projet **exclusivement défensif** : détection, triage,
investigation, reporting et formation en laboratoire contrôlé. Il ne fournit aucune
capacité offensive opérationnelle.

## Cadre légal

- Aucune action n'est menée contre des systèmes tiers sans autorisation écrite explicite.
  En France, l'accès ou le maintien frauduleux dans un système de traitement automatisé de
  données est pénalement sanctionné (articles 323-1 et suivants du Code pénal).
- Tous les exercices se déroulent dans un laboratoire local et isolé, selon les règles
  définies dans [LAB_SAFETY_RULES.md](LAB_SAFETY_RULES.md).

## Engagements

- Pas de malware opérationnel, pas d'exploit « prêt à l'emploi », pas d'outillage furtif.
- Les données d'exemple sont synthétiques ou issues des plages réservées à la
  documentation (RFC 2606 pour les domaines, RFC 5737 pour les adresses IP).
- Aucun secret (clé d'API, mot de passe, jeton) dans le code, dans les fichiers de
  configuration commités ou dans l'historique git.
- Toute fonctionnalité sensible ajoutée ultérieurement documentera explicitement ses
  limites et garde-fous.

## Périmètre du Sprint 0

Le code actuel n'effectue **aucun appel réseau**, ne traite **aucune donnée sensible** et
n'expose **aucune fonctionnalité d'analyse**. Il se limite au CLI, à la configuration, aux
logs et aux tests.

## Signaler une vulnérabilité

Ouvrir un *Security Advisory* privé via l'onglet **Security** du dépôt GitHub (de
préférence), ou à défaut contacter le mainteneur en privé. Merci de ne pas ouvrir d'issue
publique pour une vulnérabilité non corrigée. Objectif de première réponse : 7 jours.
