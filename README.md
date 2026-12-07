# Formation IA

Quatre méthodes prêtes à utiliser pour la formation « Devenir IA-native, une étape à la fois ». Un skill explique à votre assistant comment faire une tâche. Ce dépôt ne contient aucune donnée d'entreprise ; les informations que vous donnez à l'assistant sont traitées selon les règles de l'outil et de votre espace. Vous relisez et envoyez les résultats vous-même.

## Les quatre skills

- **de-ai-ify** : rend un texte plus naturel sans changer ses faits.
- **skillify** : transforme une conversation en méthode réutilisable.
- **compte-rendu** : organise les faits, décisions, actions et idées d'une réunion.
- **proposition-commerciale** : prépare une proposition à partir de vos sources.

## Créer le dépôt de votre entreprise

Cette copie privée devient votre catalogue de skills. Elle contient au départ les quatre skills de la formation ; relisez-les avant de les proposer à votre équipe. Les noms techniques `unkillable-formation-ia` et `formation-ia` restent identiques pour que le catalogue fonctionne. La mention Unkillable Companies dans les manifestes du plugin désigne l'auteur des skills d'origine, pas le propriétaire de votre dépôt.

1. Connectez-vous à GitHub. Sur la page de ce dépôt, cliquez sur **Use this template > Create a new repository**. Choisissez comme **Owner** le compte ou l'organisation GitHub de votre entreprise, donnez un nom au dépôt, sélectionnez **Private**, puis cliquez sur **Create repository**.
2. Dans votre nouveau dépôt, ouvrez `.claude-plugin/marketplace.json`, puis le crayon **Edit this file**. Dans le bloc `owner`, remplacez uniquement la ligne `"name": "Unkillable Companies"` par `"name": "Nom de votre entreprise"` en gardant les guillemets. Cliquez sur **Commit changes** pour enregistrer. Ce nom identifie le propriétaire du catalogue ; ce n'est pas nécessairement votre identifiant GitHub. Ne changez aucun autre fichier pour l'import initial.
3. Avant de connecter un outil, vérifiez que la page de votre dépôt affiche **Private**, puis ouvrez `skills/compte-rendu/SKILL.md` et vérifiez que le fichier est visible. Le catalogue référence les fichiers de votre copie, pas ceux du dépôt public.
4. **Préparez les accès** : la personne qui connecte le dépôt doit pouvoir le lire sur GitHub. Si besoin, invitez-la au dépôt privé ou à l'organisation et faites accepter l'invitation ; vérifiez les approbations GitHub requises par l'organisation. Cette personne utilise son propre compte GitHub pour autoriser l'accès.
5. **Claude Team ou Enterprise** : la personne qui configure la marketplace doit être habilitée côté Claude (propriétaire ou administrateur de l'organisation) et **Admin du dépôt GitHub**, même si elle choisit les mises à jour manuelles. Si elle n'a pas créé le dépôt, la personne qui l'a créé lui donne d'abord le rôle **Admin** sur ce dépôt. Elle active Cowork et, dans **Organization settings > Plugins & skills > Policy**, vérifie que **Cloud code execution and file creation** et **Skills** (ou **Plugins and skills** selon l'interface) sont activés : sans exécution de code, les skills ne sont pas disponibles. Elle installe l'application GitHub de Claude sur le dépôt, puis ouvre **Marketplaces > Add plugins > Sync from GitHub**, saisit `proprietaire/nom-du-depot` et autorise l'accès demandé. La synchronisation automatique est activée par défaut et nécessite la permission **Webhooks (Read & Write)** pour l'application. Pour des mises à jour manuelles, désactivez **Sync automatically** lors de la création, puis utilisez **Re-sync**. [Guide officiel](https://support.claude.com/en/articles/13837433-manage-plugins-for-your-organization) ; [prérequis Skills](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization).
6. **ChatGPT** : un administrateur ouvre **Admin Console**, sélectionne l'espace, puis **Plugins > Add > Import marketplace**. Dans **Source**, il colle l'URL GitHub de votre dépôt privé, laisse **Path** vide, clique sur **Import marketplace** et autorise GitHub avec son compte ayant accès au dépôt. Il fait valider les approbations GitHub éventuelles, puis vérifie le résultat et les droits du plugin. [Guide officiel](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github).

**Claude Code** : si vous aviez déjà installé et activé le plugin public `formation-ia` dans Claude Code, il peut prendre le pas sur la copie privée synchronisée depuis Claude, car les deux portent le même nom. Désactivez votre installation publique dans Claude Code pour utiliser la copie de l'organisation ; ne renommez pas le plugin. [Règles de priorité](https://code.claude.com/docs/en/plugins/loading.md#name-conflicts).

Les instructions suivantes concernent le dépôt public de la formation, pas votre copie privée.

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
