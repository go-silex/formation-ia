# Formation IA

Quatre méthodes prêtes à utiliser pour la formation « Devenir IA-native, une étape à la fois ». Un skill explique à votre assistant comment faire une tâche. Ce dépôt ne contient aucune donnée d'entreprise ; les informations que vous donnez à l'assistant sont traitées selon les règles de l'outil et de votre espace. Vous relisez et envoyez les résultats vous-même.

## Les quatre skills

- **de-ai-ify** : rend un texte plus naturel sans changer ses faits.
- **skillify** : transforme une conversation en méthode réutilisable.
- **compte-rendu** : organise les faits, décisions, actions et idées d'une réunion.
- **proposition-commerciale** : prépare une proposition à partir de vos sources.

## Claude sur le web ou en application

**Plugin personnel.** Sur un plan payant, ouvrez **Customize > Plugins > Add > Add marketplace > Add from a repository**, saisissez `go-silex/formation-ia`, puis ouvrez **Discover** et ajoutez `formation-ia`. Dans une organisation, la politique de l'espace peut limiter les marketplaces autorisées. [Instructions officielles](https://support.claude.com/en/articles/13837440-use-plugins-in-claude).

Pour installer un skill personnel, téléchargez son ZIP : [de-ai-ify](https://github.com/go-silex/formation-ia/releases/latest/download/de-ai-ify.zip), [skillify](https://github.com/go-silex/formation-ia/releases/latest/download/skillify.zip), [compte-rendu](https://github.com/go-silex/formation-ia/releases/latest/download/compte-rendu.zip) ou [proposition-commerciale](https://github.com/go-silex/formation-ia/releases/latest/download/proposition-commerciale.zip). Dans Claude, ouvrez **Customize > Skills**, cliquez sur **+ > Create skill > Upload a skill** et sélectionnez ce ZIP. L'exécution de code doit être activée. [Instructions officielles](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Distribution à l'organisation.** Sur Team ou Enterprise, un propriétaire peut distribuer des plugins via **Organization settings > Plugins & skills > Marketplaces** ; Cowork et Skills doivent être activés. Pour un ZIP du plugin, choisissez **Add > Upload a plugin**. Pour une synchronisation, choisissez **Add plugins > Sync from GitHub** : le dépôt GitHub de la marketplace d'organisation doit être privé ou interne, et non ce dépôt public. Les membres installent ensuite le plugin disponible depuis **Customize > Plugins > Discover**. [Instructions officielles](https://support.claude.com/en/articles/13837433-manage-plugins-for-your-organization).

## Claude Code

Dans le terminal :

```bash
claude plugin marketplace add go-silex/formation-ia
claude plugin install formation-ia@unkillable-formation-ia
```

[Documentation officielle](https://code.claude.com/docs/en/plugins/install).

## ChatGPT

Téléchargez le ZIP du skill choisi parmi les liens ci-dessus, puis téléversez-le dans **Plugins > Skills > Add > Upload from your computer**. Les skills sont disponibles dans les espaces éligibles Business, Enterprise, Healthcare et Edu, selon les réglages de l'espace et la disponibilité du produit ; ils ne sont pas disponibles sur Plus. [Documentation Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

Un administrateur d'un espace éligible peut importer le catalogue GitHub pour l'équipe : dans **Admin Console**, choisissez l'espace, puis **Plugins > Add > Import marketplace**. Dans **Source**, saisissez `https://github.com/go-silex/formation-ia`, laissez **Path** vide, sélectionnez **Import marketplace** et autorisez l'accès GitHub. Vérifiez ensuite les résultats et les règles d'installation du plugin. [Documentation de l'import](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github).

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
