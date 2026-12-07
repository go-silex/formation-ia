# Formation IA

Quatre méthodes prêtes à utiliser pour la formation « Devenir IA-native, une étape à la fois ». Un skill explique à votre assistant comment faire une tâche. Les informations de votre entreprise restent dans vos propres sources. Vous relisez et envoyez les résultats vous-même.

## Les quatre skills

- **de-ai-ify** : rend un texte plus naturel sans changer ses faits.
- **skillify** : transforme une conversation en méthode réutilisable.
- **compte-rendu** : organise les faits, décisions, actions et idées d'une réunion.
- **proposition-commerciale** : prépare une proposition à partir de vos sources.

## Avant de commencer

Les instructions ci-dessous concernent la version publiée sur `main`. Tant que la première version est en cours de revue, les quatre skills sont disponibles sur la branche `feat/skills-v0.1.0`, pas encore sur `main`.

## Claude sur le web ou en application

Pour installer un skill personnel, téléchargez le dépôt depuis GitHub, puis compressez le dossier du skill choisi, par exemple `skills/compte-rendu`, en ZIP. Dans Claude, ouvrez **Customize > Skills**, cliquez sur **+ > Create skill > Upload a skill** et sélectionnez ce ZIP. L'exécution de code doit être activée. [Instructions officielles](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Pour une organisation Team ou Enterprise, un propriétaire peut distribuer des plugins via **Organization settings > Plugins & skills > Marketplaces**. Attention : Claude ne synchronise pas une marketplace d'organisation depuis un dépôt GitHub public ; utiliser un dépôt privé ou interne de l'organisation, ou téléverser le plugin en ZIP. Les membres installent ensuite le plugin disponible depuis **Customize > Plugins > Discover**. [Instructions officielles](https://support.claude.com/en/articles/13837433-manage-plugins-for-your-organization).

## Claude Code

Dans le terminal :

```bash
claude plugin marketplace add go-silex/formation-ia
claude plugin install formation-ia@unkillable-formation-ia
```

[Documentation officielle](https://code.claude.com/docs/en/plugins/install).

## ChatGPT

Dans **Skills > Create > Upload from your computer**, téléversez le skill choisi ; les accès dépendent de votre offre et des réglages de votre espace. [Documentation Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

Dans un espace Business, un administrateur ou propriétaire peut importer le catalogue GitHub pour l'équipe : **Workspace settings > Plugins > Add > Import marketplace**, puis `go-silex/formation-ia`. [Documentation de l'import](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github).

## Codex

Dans une conversation Codex, demandez à l'installateur de skills d'installer les dossiers souhaités depuis `go-silex/formation-ia`, par exemple : « Installe `skills/compte-rendu` depuis `go-silex/formation-ia` avec le skill installer. » Répétez pour les autres dossiers. [Documentation officielle](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-installer/SKILL.md).

## OMP

Dans le terminal :

```bash
omp plugin marketplace add go-silex/formation-ia
omp plugin install formation-ia@unkillable-formation-ia
```

Dans une session déjà ouverte, lancez `/reload-plugins`. [Documentation officielle](https://github.com/can1357/oh-my-pi/blob/main/docs/marketplace.md).

## Licence

[MIT](LICENSE), Unkillable Companies.
