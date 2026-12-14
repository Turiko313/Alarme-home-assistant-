# Changelog

Toutes les modifications notables de ce projet seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

## [1.8.0] - 2026-12-14

- L’armement en Présence accepte une demande d’Absence pendant le délai de sortie. L’échéance initiale et les contrôles d’autorisation sont conservés.
- Au réarmement, les zones encore ouvertes ou indisponibles sont signalées jusqu’à leur retour à la normale. Un changement d’attribut seul ne relance plus le délai d’entrée.
- Le dernier incident confirmé reste consultable après désarmement. Un journal de dix incidents conserve la date, la zone, le mode et la fin d’incident. Les interruptions sont signalées à la reprise.
- La carte Lovelace affiche le compte à rebours et le journal. Une mise à jour sans rapport avec le panneau ne perturbe plus la saisie.

### Mise à jour

Installer depuis Marketplace et redémarrer Home Assistant à un moment adapté. Pour la carte fournie, utiliser la ressource `/alarme_personnalisee/alarme-personnalisee-card.js?v=1.8.0` et actualiser la page. Les incidents précédant cette version ne sont pas reconstitués.

Les automatisations d’armement, les destinataires des notifications et les équipements physiques restent gérés dans chaque installation Home Assistant.

## [1.7.1] - 2026-12-13

### Corrigé

- Passage direct du mode Présence au mode Absence sur demande d’armement, sans désarmement ni nouveau délai de sortie. Le code d’armement reste exigé si cette option est activée.

## [1.7.0] - 2026-07-29

### Ajouté

- Prise en charge directe des événements natifs Home Assistant `tag_scanned`.
- Sélection des tags RFID par leur nom Home Assistant et leur `tag_id`.
- Événement de désarmement enrichi avec la personne, le nom du tag, son identifiant et l'appareil lecteur.

### Modifié

- L'écran de configuration affiche désormais les tags regroupés par personne, sans demander d'entité lecteur ni de valeur d'état.
- Les identifiants longs sont raccourcis visuellement tout en restant stockés intégralement.

### Compatibilité

- Les anciennes configurations lecteur/valeur restent fonctionnelles, mais les nouveaux ajouts utilisent les tags Home Assistant natifs.
- 27 tests automatisés réussissent avec plus de 95 % de couverture.

## [1.6.3] - 2026-07-29

### Ajouté

- Affichage des badges RFID/NFC existants regroupés par nom familier.
- Possibilité d'associer plusieurs badges, lecteurs ou téléphones à une même personne.
- Modification individuelle du nom, du lecteur et de la valeur attendue d'un badge existant.
- Sélection plus lisible lors de la modification ou de la suppression d'un badge.
- Délai de grâce configurable au démarrage avant la surveillance et les alertes Repairs.
- Armement automatique configurable en mode Présence lorsque l'état restauré est désarmé.
- Priorité au mode armé restauré et aux commandes manuelles reçues pendant le délai de grâce.

### Compatibilité

- Le format de configuration reste inchangé : les badges existants sont regroupés automatiquement sans migration.
- Les états de capteurs reçus pendant le délai de grâce sont ignorés afin d'éviter les faux déclenchements et faux défauts.

## [1.6.2] - 2026-07-29

### Ajouté

- Nom convivial du capteur responsable dans l'attribut `triggered_by_name` et l'événement `alarme_personnalisee.triggered`.
- Notification système Home Assistant indiquant le nom et l'identifiant du capteur responsable au déclenchement.
- Bandeau visible dans la carte Lovelace pendant le délai d'entrée et le déclenchement.
- Exemples de notifications indiquant le nom et l'identifiant du capteur responsable.
- Couverture de tests supérieure à 95 %, avec le flux de configuration entièrement couvert et un seuil CI fixé à 95 %.

## [1.6.1] - 2026-07-29

### Modifié

- L'armement continue lorsqu'une zone du mode demandé est ouverte, inconnue, indisponible ou absente.
- Ces zones sont temporairement contournées, puis réintégrées automatiquement dès leur retour à `off`.
- Une ouverture ultérieure d'une zone réintégrée déclenche normalement le délai d'entrée.

### Ajouté

- Attribut `bypassed_sensors`, alerte Repairs et événement `alarme_personnalisee.bypassed_sensors_changed`.
- Affichage des zones contournées dans la carte Lovelace.
- Tests du cycle complet ouverture, contournement, fermeture, réintégration et nouvelle ouverture.

## [1.6.0] - 2026-07-29

### Ajouté

- Restauration du mode armé, du compteur et des dernières informations après un redémarrage.
- Alerte Repairs lorsque des zones ou lecteurs de badge sont absents, inconnus ou indisponibles.
- Événement `alarme_personnalisee.sensor_availability_changed` utilisable pour les notifications personnelles.
- Carte Lovelace `custom:alarme-personnalisee-card` responsive, avec commandes, PIN temporaire, statistiques et état des zones.
- Tests de restauration et de cycle de vie des alertes Repairs.

### Sécurité

- Les états transitoires (`arming`, `pending`, `triggered`) ne reprennent pas un ancien minuteur après redémarrage : l'intégration restaure directement le dernier mode armé connu.
- Une alerte de niveau erreur signale immédiatement une protection réduite due à un capteur indisponible.

## [1.5.0] - 2026-07-29

### Corrigé

- Compatibilité avec la propriété `alarm_state` de Home Assistant 2025.11+.
- Valeur `datetime` valide pour le capteur d'horodatage.
- Refus d'armer lorsqu'un capteur surveillé est déjà actif.
- Vérification exacte de la valeur des badges provenant d'un lecteur `sensor`.
- Ciblage correct de l'alarme par le bouton, les capteurs et le service, y compris avec plusieurs instances.
- Conservation des temporisations actives lors d'une modification d'option.
- Valeur par défaut correcte de 180 secondes pour la durée de déclenchement.
- Cycle de vie du service de réinitialisation et des abonnements.
- Encodage UTF-8 des fichiers du dépôt.

### Ajouté

- Tests fonctionnels automatisés et contrôle Ruff.
- Noms traduits et catégories pour les entités.
- Événements `alarme_personnalisee.armed` et `alarme_personnalisee.disarmed`.

### Supprimé

- Ancien panneau HTML non enregistré et non fonctionnel.
- Module de services dupliqué et invalide.

## [1.4.1] - 2025-12-29
### Corrigé et Optimisé
- Nettoyage des timers (prévention des fuites mémoire) dans `alarm_control_panel.py`.
- Corrections mineures pour robustesse.

## [1.4.0] - 2025-12-28

### Ajouté
- **?? Système de badges RFID/NFC** : Désarmement automatique via badges
  - Configuration de badges avec noms personnalisés
  - Support de multiples lecteurs (sensors ou binary_sensors)
  - Événement `alarme_personnalisee.badge_disarm` émis à chaque utilisation
  - Logs détaillés de qui a désarmé et quand
  - Gestion complète via interface UI (ajout/suppression)

### Modifié
- **Configuration restructurée en menu** :
  - Menu principal avec 3 sections : Général, Capteurs, Badges
  - Interface plus claire et organisée
  - Facilite l'ajout de badges un par un

### Supprimé
- **Option "Comportement toggle"** : Supprimée pour simplifier
  - Le comportement est maintenant **toujours idempotent**
  - Armer un mode déjà actif n'a aucun effet
  - Plus de confusion possible

### Sécurité
- Les badges désarment l'alarme même en état PENDING ou TRIGGERED
- Événements dédiés pour tracer l'utilisation des badges

## [1.3.4] - 2025-12-28

### Modifié
- **? BREAKING CHANGE** : Le comportement toggle est maintenant **DÉSACTIVÉ PAR DÉFAUT**
  - Comportement idempotent par défaut : Parfait pour les automatisations
  - Armer un mode déjà actif n'a aucun effet (au lieu de désarmer)
  - Pour réactiver le toggle : Cochez l'option dans la configuration

### Raison du changement
- La plupart des utilisateurs utilisent des automatisations
- Le comportement toggle peut causer des désarmements accidentels
- Plus sûr et plus prévisible pour un usage quotidien

## [1.3.3] - 2025-12-28

### Ajouté
- **Option "Comportement toggle"** : Nouvelle option pour désactiver le comportement toggle
  - Par défaut : **Activé** (comportement actuel)
  - Si **désactivé** : Les automatisations peuvent armer plusieurs fois sans désarmer (idempotent)
  - Utile pour éviter que les automatisations désarment l'alarme si elle est déjà armée

### Modifié
- Le comportement toggle est maintenant **optionnel** et configurable
- Quand toggle désactivé : Armer un mode déjà actif n'a aucun effet (au lieu de désarmer)

### Corrigé
- **?? BUG AUTOMATISATIONS** : Les automatisations qui arment l'alarme ne la désarment plus si elle est déjà armée (quand toggle désactivé)

## [1.3.2] - 2025-12-28

### Corrigé
- **?? ERREUR UTF-8** : Retrait de tous les accents dans les fichiers Python pour éviter les erreurs d'encodage
  - Fichiers corrigés : `button.py`, `sensor.py`, `switch.py`, `number.py`
  - Les traductions avec accents restent dans les fichiers JSON (qui supportent l'UTF-8)

## [1.3.1] - 2025-12-28

### Corrigé
- **?? BUG CRITIQUE** : Les capteurs sont maintenant surveillés **pendant le délai d'armement**
  - Avant : Si un capteur s'ouvrait pendant l'armement, l'alarme s'armait quand même
  - Maintenant : L'armement est **annulé automatiquement** si un capteur se déclenche
  - Un événement `alarme_personnalisee.arming_cancelled` est émis avec le capteur responsable

### Ajouté
- Nouvel événement `alarme_personnalisee.arming_cancelled` émis quand l'armement est annulé

### Sécurité
- Amélioration significative de la sécurité : impossible d'armer avec une porte/fenêtre ouverte

## [1.3.0] - 2025-12-28

### Ajouté
- **Nouvelles entités pour une meilleure intégration** :
  - `button.alarme_reset_trigger_count` : Bouton pour réinitialiser le compteur de déclenchements
  - `sensor.alarme_trigger_count` : Capteur affichant le nombre de déclenchements
  - `sensor.alarme_last_triggered_by` : Capteur affichant le dernier capteur déclencheur
  - `sensor.alarme_last_changed_at` : Capteur timestamp du dernier changement d'état
  - `switch.alarme_rearm_after_trigger` : Interrupteur pour activer/désactiver le réarmement automatique
  - `number.alarme_arming_time` : Contrôle du délai d'armement (0-600 secondes)
  - `number.alarme_delay_time` : Contrôle du délai d'entrée (0-600 secondes)
  - `number.alarme_trigger_time` : Contrôle de la durée de déclenchement (0-1800 secondes)

### Modifié
- Les nouvelles entités permettent de contrôler les paramètres de l'alarme sans passer par la configuration
- Toutes les entités sont regroupées sous un même "device" dans Home Assistant
- Le service `reset_trigger_count` est conservé pour compatibilité

### Amélioré
- Traductions françaises et anglaises complètes pour toutes les nouvelles entités
- Les entités se mettent à jour automatiquement quand l'alarme change d'état
- Interface plus intuitive avec des entités visibles et contrôlables

## [1.2.1] - 2025-12-28

### Corrigé
- **Service reset_trigger_count** : Intégré directement dans `__init__.py` pour garantir son chargement
- **Panneau HTML** : Code simplifié et robusté avec meilleure gestion des erreurs
- **Connexion hass** : Amélioration de la détection de l'objet hass depuis l'iframe
- **Logs de débogage** : Ajout de messages console pour faciliter le diagnostic

### Ajouté
- **Guide de dépannage** : Fichier `TROUBLESHOOTING.md` complet avec :
  - Checklist de vérification après installation
  - Solutions aux problèmes courants
  - Commandes utiles pour RPI5
  - Instructions de diagnostic

### Modifié
- Design du panneau simplifié avec emojis au lieu d'icônes MDI
- Meilleure gestion des erreurs dans le panneau
- Messages d'erreur plus explicites

## [1.2.0] - 2025-01-XX

### Ajouté
- **Panneau personnalisé dans la barre latérale** :
  - Nouveau panneau "Alarme" accessible directement depuis la sidebar
  - Interface visuelle avec l'état de l'alarme en temps réel
  - Affichage des statistiques (nombre de déclenchements, dernier capteur déclenché)
  - Liste des capteurs surveillés par mode avec leur état actuel
  - Journal des événements des dernières 24 heures
  - Actions rapides : modifier les paramètres, réinitialiser le compteur, actualiser
  
### Modifié
- Interface améliorée avec design moderne et responsive
- Mise à jour automatique des données toutes les 5 secondes

## [1.1.0] - 2025-01-XX

### Ajouté
- **Attributs enrichis** : 
  - `triggered_count` : Compteur de déclenchements
  - `last_triggered_by` : Dernier capteur ayant déclenché l'alarme
  - `last_changed_at` : Horodatage du dernier changement d'état
  - `last_armed_state` : Dernier état d'armement
  - `monitored_sensors` : Liste des capteurs surveillés par mode

- **Événement personnalisé** :
  - `alarme_personnalisee.triggered` : Émis lors du déclenchement avec les détails
  
- **Service personnalisé** :
  - `alarme_personnalisee.reset_trigger_count` : Réinitialise le compteur de déclenchements

- **Traductions** :
  - Ajout de la traduction anglaise complète (en.json)
  - Amélioration de la traduction française (fr.json)

- **Documentation** :
  - Fichier `EXAMPLES.md` avec 10 exemples d'automatisations
  - Fichier `services.yaml` pour la documentation des services
  - `CHANGELOG.md` pour suivre les versions

### Modifié
- Mise à jour de la version minimale Home Assistant vers 2024.1.0
- Amélioration du README avec toutes les nouvelles fonctionnalités
- Mise à jour du manifest.json avec les bonnes URLs du projet
- Amélioration de hacs.json pour une meilleure intégration HACS

### Technique
- Ajout de `dt_util` pour la gestion des horodatages
- Meilleure gestion des données dans `hass.data`
- Nettoyage amélioré lors du déchargement de l'intégration

## [1.0.0] - 2024-12-XX

### Ajouté
- Version initiale de l'intégration
- Support des modes Armed Home, Armed Away et Armed Vacation
- Comportement de bascule pour l'armement/désarmement
- Configuration via l'interface utilisateur
- Support du code PIN avec codes séparés pour armement/désarmement
- Code d'urgence avec événement dédié
- Temporisations configurables (armement, entrée, déclenchement)
- Sélection des capteurs par mode
- Option de réarmement automatique après déclenchement
- Compatibilité HACS
