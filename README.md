# Alarme Personnalisée pour Home Assistant

[Dernière version publiée](https://github.com/Turiko313/Alarme-home-assistant-/releases/latest)

Ce composant personnalisé pour Home Assistant vous permet de créer une alarme de sécurité flexible et configurable avec des entités dédiées pour un contrôle total.

## Fonctionnalités

-   **Modes d'alarme multiples :** Prend en charge les modes `À domicile` (armed_home), `Extérieur` (armed_away), et `Vacances` (armed_vacation).
-   **Commandes idempotentes :** Répéter une commande d'armement déjà active ne désarme jamais l'alarme par accident.
-   **Désarmement par badges RFID/NFC :** Configurez des badges pour désarmer automatiquement l'alarme sans code PIN.
-   **Entités dédiées** : Contrôlez tous les aspects de l'alarme via des entités natives Home Assistant :
    - **Bouton** : Réinitialiser le compteur de déclenchements
    - **Capteurs** : Nombre de déclenchements, dernier capteur, dernier changement
    - **Interrupteur** : Activer/désactiver le réarmement automatique
    - **Contrôles numériques** : Modifier les délais d'armement, d'entrée et de déclenchement en temps réel
-   **Configuration facile :** Entièrement configurable via l'interface utilisateur de Home Assistant.
-   **Déclencheurs personnalisables :** Définissez les capteurs qui déclencheront l'alarme.
-   **Suivi avancé :** Compteur de déclenchements, dernier capteur déclenché, horodatage des changements.
-   **Restauration après redémarrage :** Le mode armé et le compteur de déclenchements sont restaurés automatiquement.
-   **Démarrage sécurisé :** Une période de grâce laisse aux intégrations et capteurs le temps de démarrer avant les contrôles de disponibilité.
-   **Mode Présence au démarrage :** Si aucun mode armé n'est restauré, l'alarme peut s'armer automatiquement en mode Présence.
-   **Surveillance de disponibilité :** Une alerte Repairs apparaît si une zone ou un lecteur de badge est absent, inconnu ou indisponible.
-   **Armement avec zone ouverte :** L'alarme s'arme quand même, signale les zones ouvertes ou inconnues et les réintègre automatiquement après leur fermeture.
-   **Événements personnalisés :** Événements pour les déclenchements et les désarmements d'urgence.
-   **Journal d’incidents** — Les dix derniers déclenchements confirmés sont disponibles sur le panneau et dans la carte fournie.

## Installation

### Via Marketplace

1. Dans Marketplace, rechercher **Alarme Personnalisée** parmi les intégrations.
2. Si nécessaire, ajouter le dépôt personnalisé `https://github.com/Turiko313/Alarme-home-assistant-` dans la catégorie Intégration.
3. Installer la version souhaitée et redémarrer Home Assistant à un moment adapté.

### Manuelle

1.  Téléchargez la dernière version depuis la page des [Releases](https://github.com/Turiko313/Alarme-home-assistant-/releases).
2.  Copiez le dossier `custom_components/alarme_personnalisee` dans le répertoire `custom_components` de votre installation Home Assistant.
3.  Redémarrez Home Assistant.

## Configuration

1.  Allez dans **Paramètres** > **Appareils et services**.
2.  Cliquez sur **Ajouter une intégration** et recherchez **Alarme Personnalisée**.
3.  Suivez les instructions à l'écran pour configurer votre alarme :
    *   **Code d'armement/désarmement :** Définissez un code PIN (optionnel).
    *   **Temporisations :** Configurez les délais d'armement, d'entrée et de déclenchement.
    *   **Démarrage :** Configurez le délai de grâce et l'armement automatique en mode Présence.
    *   **Capteurs :** Sélectionnez les capteurs pour chaque mode d'alarme.
    *   **Tags RFID/NFC :** Autorisez les tags Home Assistant pouvant désarmer l'alarme (optionnel).

## Configuration des tags RFID/NFC

L'intégration écoute directement les événements natifs `tag_scanned` de Home Assistant. Le lecteur RFID n'est donc pas une entité à configurer dans l'alarme : seul le `tag_id` du badge doit être autorisé.

### Configuration

1.  Allez dans **Paramètres** > **Appareils et services** > **Alarme Personnalisée** > **Configurer**.
2.  Accédez à l'onglet **Tags RFID**.
3.  Les tags déjà configurés sont regroupés par personne, avec leur nom Home Assistant et un identifiant raccourci.
4.  Choisissez l'action souhaitée :
    *   **Ajouter un tag RFID :** sélectionne un tag déjà connu de Home Assistant ou accepte un `tag_id` collé manuellement.
    *   **Ajouter un tag à une personne :** associe un autre badge ou porte-clés à la même personne.
    *   **Modifier un tag :** change la personne ou le tag associé.
    *   **Supprimer un tag :** retire uniquement le tag sélectionné.

Par exemple, une automatisation Home Assistant utilisant :

```yaml
triggers:
  - trigger: tag
    tag_id: 11111111-1111-1111-1111-111111111111
```

correspond directement au même `tag_id` dans l'intégration. Les anciennes configurations basées sur une entité lecteur et une valeur restent reconnues en arrière-plan, mais les nouveaux ajouts utilisent uniquement les tags natifs.

## Comportement au démarrage

Par défaut, l'intégration attend **30 secondes** après le démarrage complet de Home Assistant avant de contrôler la disponibilité des capteurs. Pendant cette période :

- aucun avertissement Repairs n'est créé pour un capteur qui n'a pas encore restauré son état ;
- les changements transitoires des capteurs sont ignorés ;
- aucune ouverture de démarrage ne peut déclencher l'alarme par erreur.

Après ce délai :

- si l'alarme était armée avant le redémarrage, son mode précédent reste prioritaire ;
- si elle était désarmée, elle démarre un armement normal en mode **Présence** lorsque l'option correspondante est activée ;
- une zone encore ouverte ou inconnue est contournée temporairement, puis réintégrée à sa fermeture ;
- une commande manuelle envoyée pendant le délai n'est jamais remplacée par l'armement automatique.

Ces deux réglages sont disponibles dans **Configurer > Paramètres généraux** :

- **Délai de grâce au démarrage**, réglable de 0 à 300 secondes ;
- **Armer en mode Présence après le démarrage**, activé par défaut.

### Lecteurs compatibles

Tout lecteur qui crée un événement Home Assistant `tag_scanned` est compatible, notamment les lecteurs RFID/NFC ESPHome et les tags lus par l'application mobile Home Assistant.

### Fonctionnement

-   Lorsqu'un `tag_id` configuré est scanné, l'alarme se désarme automatiquement
-   Fonctionne même si l'alarme est en état `pending` ou `triggered`
-   Un événement `alarme_personnalisee.badge_disarm` indique la personne, le tag et l'appareil qui a lu le tag
-   Un tag inconnu est ignoré

## Entités créées

Après l'installation, les entités suivantes seront disponibles :

### Entité principale
- `alarm_control_panel.alarme` - L'entité d'alarme principale

### Capteurs
- `sensor.alarme_trigger_count` - Nombre total de déclenchements
- `sensor.alarme_last_triggered_by` - Nom du dernier capteur ayant déclenché l'alarme
- `sensor.alarme_last_changed_at` - Horodatage du dernier changement d'état

### Contrôles
- `button.alarme_reset_trigger_count` - Réinitialise le compteur de déclenchements
- `switch.alarme_rearm_after_trigger` - Active/désactive le réarmement automatique
- `number.alarme_arming_time` - Contrôle le délai d'armement (0-600s)
- `number.alarme_delay_time` - Contrôle le délai d'entrée (0-600s)
- `number.alarme_trigger_time` - Contrôle la durée de déclenchement (0-1800s)

Toutes ces entités sont regroupées sous le même appareil "Alarme Personnalisée" pour une meilleure organisation.

## Utilisation dans Lovelace

L'intégration fournit désormais sa propre carte moderne, sans dépendance à `button-card`.

### 1. Enregistrer la ressource

Dans **Paramètres > Tableaux de bord > Ressources**, ajoutez :

- URL : `/alarme_personnalisee/alarme-personnalisee-card.js?v=1.8.0`
- Type : **Module JavaScript**

Rechargez ensuite complètement le navigateur. Lors d'une future mise à jour, adaptez le numéro après `?v=` pour éviter de conserver une ancienne version en cache.

### 2. Ajouter la carte

La carte **Alarme Personnalisée** apparaît dans le sélecteur de cartes. Elle peut également être ajoutée manuellement :

```yaml
type: custom:alarme-personnalisee-card
entity: alarm_control_panel.alarme
name: Alarme maison
show_sensors: true
```

Elle fournit :

- les commandes Domicile, Absent, Vacances et Désarmer ;
- un champ PIN qui n'enregistre pas le code dans le tableau de bord ;
- le compteur, le dernier déclencheur et le dernier changement ;
- l'état de chaque zone, les capteurs indisponibles et les zones temporairement contournées ;
- une mise en page compatible avec les vues Sections et les appareils mobiles.

## Attributs et Services

### Attributs

-   `transition_end` indique l’échéance de la temporisation active en UTC.
-   `incidents` contient au plus dix déclenchements confirmés, du plus récent au plus ancien. Chaque entrée inclut `at`, `sensor`, `name`, `mode`, puis `end` et `resolution` après clôture. Les résolutions possibles sont `rearmed`, `timeout`, `interrupted`, `badge`, `user`, `automation` et `service`. L’origine est indicative, selon le contexte transmis par Home Assistant. Un appel lié à une automatisation ne permet pas d’identifier la personne qui l’a lancé.
-   `last_interruption` indique l’état transitoire interrompu et la date de sa restauration. La reprise conserve le mode armé connu sans relancer la sirène.
-   Le journal est restauré avec le dernier état disponible dans Home Assistant. Il ne contient ni code, ni identifiant de badge, ni identifiant d’utilisateur. Les noms des zones sont visibles aux utilisateurs ayant accès au panneau. Réinitialiser le compteur ne supprime pas le journal. Les anciens incidents ne sont pas importés.
-   `triggered_count`: Nombre total de fois que l'alarme a été déclenchée.
-   `triggered_by` indique le capteur à l’origine du délai d’entrée ou de l’incident en cours.
-   `triggered_by_name` donne le nom de ce capteur. Le capteur de diagnostic conserve la dernière cause confirmée après désarmement.
-   `last_changed_at`: Horodatage ISO du dernier changement d'état.
-   `last_armed_state`: Dernier état d'armement avant désarmement.
-   `monitored_sensors`: Liste des capteurs surveillés par mode (away, home, vacation).
-   `bypassed_sensors`: Zones temporairement ignorées jusqu'à leur prochain état fermé (`off`).

### Services

Les services suivants peuvent être appelés dans vos automatisations ou scripts :

-   `alarm_control_panel.alarm_arm_home`
-   `alarm_control_panel.alarm_arm_away`
-   `alarm_control_panel.alarm_arm_vacation`
-   `alarm_control_panel.alarm_disarm`
-   `alarme_personnalisee.reset_trigger_count` - Réinitialise le compteur de déclenchements

Les commandes d'armement sont idempotentes : appeler à nouveau le même service ne désarme pas l'alarme.

Si une zone du mode demandé est déjà ouverte, inconnue, indisponible ou absente, l'armement continue. La zone apparaît dans `bypassed_sensors` et dans **Paramètres > Système > Réparations**. Dès qu'elle transmet `off`, elle est automatiquement réintégrée : son prochain passage à `on` lance normalement le délai d'entrée.

Quand l'alarme passe réellement à l'état `triggered`, une notification persistante apparaît automatiquement dans Home Assistant avec le nom convivial et l'identifiant du capteur responsable. Une nouvelle occurrence met à jour cette notification au lieu d'en accumuler plusieurs. L'événement ci-dessous reste disponible pour envoyer la même information vers un téléphone ou une personne précise.

### Événements

L'intégration émet les événements suivants :

-   `alarme_personnalisee.triggered` - Déclenché quand l'alarme se déclenche
  - `entity_id`: ID de l'entité d'alarme
  - `triggered_by`: ID du capteur qui a déclenché l'alarme
  - `triggered_by_name`: Nom convivial du capteur qui a déclenché l'alarme
  - `timestamp`: Horodatage du déclenchement
  
-   `alarme_personnalisee.urgence` - Déclenché lors d'un désarmement avec le code d'urgence
  - `entity_id`: ID de l'entité d'alarme

-   `alarme_personnalisee.badge_disarm` - Déclenché lors d'un désarmement par tag RFID/NFC
  - `entity_id`: ID de l'entité d'alarme
  - `badge_name`: Personne associée au tag
  - `tag_id`: Identifiant natif du tag Home Assistant
  - `tag_name`: Nom lisible du tag
  - `tag_device_id`: Appareil Home Assistant ayant lu le tag, si disponible
  - `timestamp`: Horodatage du désarmement

-   `alarme_personnalisee.sensor_availability_changed` - Émis lorsque la disponibilité des zones ou lecteurs change
  - `entity_id`: ID de l'entité d'alarme
  - `available`: `true` quand tous les capteurs sont disponibles
  - `unavailable_sensors`: Liste des entités indisponibles
  - `timestamp`: Horodatage du changement

-   `alarme_personnalisee.bypassed_sensors_changed` - Émis lorsque la liste des zones temporairement contournées change
  - `entity_id`: ID de l'entité d'alarme
  - `bypassed_sensors`: Liste des zones encore contournées
  - `sensor_states`: État observé lors de leur contournement
  - `timestamp`: Horodatage du changement

### Exemple d'automatisation

```yaml
automation:
  - alias: "Notification déclenchement alarme"
    trigger:
      - platform: event
        event_type: alarme_personnalisee.triggered
    action:
      - service: notify.mobile_app
        data:
          title: "🚨 Alarme déclenchée!"
          message: >-
            Déclenchement causé par
            {{ trigger.event.data.triggered_by_name }}
            ({{ trigger.event.data.triggered_by }})

  - alias: "Notification désarmement par badge"
    trigger:
      - platform: event
        event_type: alarme_personnalisee.badge_disarm
    action:
      - service: notify.mobile_app
        data:
          title: "🔓 Alarme désarmée"
          message: >-
            {{ trigger.event.data.badge_name }} a désarmé l'alarme
            avec {{ trigger.event.data.tag_name }}

  - alias: "Alerte capteurs d'alarme indisponibles"
    trigger:
      - platform: event
        event_type: alarme_personnalisee.sensor_availability_changed
    condition:
      - condition: template
        value_template: "{{ not trigger.event.data.available }}"
    action:
      - service: notify.mobile_app_votre_telephone
        data:
          title: "⚠️ Protection de l'alarme réduite"
          message: >-
            Capteurs indisponibles :
            {{ trigger.event.data.unavailable_sensors | join(', ') }}

  - alias: "Alerte zones contournées à l'armement"
    trigger:
      - platform: event
        event_type: alarme_personnalisee.bypassed_sensors_changed
    condition:
      - condition: template
        value_template: "{{ trigger.event.data.bypassed_sensors | count > 0 }}"
    action:
      - service: notify.mobile_app_votre_telephone
        data:
          title: "⚠️ Alarme armée avec une zone ouverte"
          message: >-
            Zones temporairement contournées :
            {{ trigger.event.data.bypassed_sensors | join(', ') }}
```

---

N'hésitez pas à ouvrir une [issue](https://github.com/Turiko313/Alarme-home-assistant-/issues) si vous rencontrez des problèmes ou avez des suggestions d'amélioration.
