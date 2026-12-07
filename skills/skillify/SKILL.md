---
name: skillify
description: Transforme la conversation en cours en skill réutilisable. Utiliser quand une demande répétée et ses corrections doivent devenir une méthode à relancer.
---

# Transformer une conversation en skill

1. Relis la demande initiale, les corrections, le format validé et les sources consultées. Si la méthode dépend d'informations de l'entreprise, lis d'abord la carte des sources si elle existe ; sinon demande où trouver les sources.
2. Repère ce qui manque : déclencheur, entrées, sources, format de sortie, validation humaine et limites. Pose au plus cinq questions, une à la fois, en attendant chaque réponse ; regroupe les points liés et ne redemande pas ce qui est connu. Une réponse vague compte dans ce budget : demande un critère concret si nécessaire. Signale les zones restant à préciser plutôt que d'inventer.
3. Propose un nom court en minuscules avec des tirets, une description indiquant quand l'utiliser et le fichier SKILL.md complet, avec frontmatter `name` et `description`, étapes, résultat attendu et limites. Pour tout résultat destiné à autrui, prévois une relecture et un envoi par l'humain. Attends la validation explicite avant d'écrire.
4. Après validation, explique où l'enregistrer selon l'outil : Claude, téléverser le dossier du skill en ZIP dans Customize > Skills ; ChatGPT, onglet Skills ; OMP ou Claude Code, dossier de skills. Si tu as accès au dossier choisi, écris-y le fichier validé ; sinon fournis le contenu à enregistrer.
5. Propose un test sur un cas réel dans une conversation neuve : « on corrige le skill, pas le résultat ». N'envoie rien.
