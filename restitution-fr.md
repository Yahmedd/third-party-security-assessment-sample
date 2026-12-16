# Note de restitution : évaluation sécurité de Clarivo HR

> Entreprises et données fictives, créées pour un portfolio.

**Destinataires :** Direction des ressources humaines, RSSI de Velmora Payments
**Objet :** choix de Clarivo HR comme solution RH et paie
**Avis :** favorable sous conditions

## En bref

Clarivo HR hébergera les données de paie de nos salariés, y compris leurs coordonnées bancaires. Le fournisseur est donc classé en niveau 1 et a reçu le questionnaire complet (31 questions), avec une séance de revue des preuves.

Le score pondéré est de 75 %. Les bases sont solides : données chiffrées et hébergées dans l'UE, MFA imposé aux administrateurs, accord de traitement conforme à l'article 28 du RGPD, test d'intrusion externe récent sans vulnérabilité critique.

Sept réponses reposent uniquement sur la déclaration du fournisseur. Nous demanderons les preuves correspondantes dans les 90 jours.

## Trois points à régler avant la signature

1. Périmètre de la certification ISO 27001 : le certificat est valide mais ne couvre pas le module de paie que nous utiliserions. Clarivo doit s'engager à l'inclure lors du prochain audit de surveillance, ou fournir un rapport d'assurance indépendant qui le couvre.
2. Délai de notification des incidents : le contrat prévoit 72 heures. Il nous faut 24 heures pour tenir nos propres obligations de déclaration. La clause doit être modifiée.
3. Plan de reprise d'activité : il n'a pas été testé depuis 2024. Le contrat doit prévoir un test dans les 90 jours suivant la signature, avec communication des résultats.

## Plan d'action sous 90 jours

Neuf points moyens sont à inscrire dans un plan de remédiation daté, notamment :

- SSO SAML : il n'est disponible qu'avec l'offre Enterprise. À inclure dans le contrat.
- Vulnérabilités critiques : le délai de correction est de 30 jours, nous demandons 15 jours.
- Fin de contrat : nous voulons une attestation écrite de suppression des données et une durée maximale de conservation des sauvegardes.
- Droit d'audit : à négocier en cas d'incident majeur ou à la demande d'un régulateur.
- Contrôles d'antécédents : ils doivent couvrir aussi le personnel du support paie.

Le détail des constats, des actions et des références (ISO 27001, NIS2, DORA, RGPD) figure dans le [rapport complet](report/clarivo-hr_assessment.md).

## Risques résiduels

Les constats ont été traduits en 7 risques, analysés selon l'ISO 27005 (vraisemblance et impact de 1 à 4). Avant traitement, 4 sont élevés et 3 moyens. Avec les clauses ci-dessus, 4 deviennent faibles. Trois restent moyens et demandent une acceptation formelle de leur propriétaire :

- R-01, vol des données de paie dans un module hors périmètre certifié : Direction des ressources humaines ;
- R-05, exploitation d'une vulnérabilité critique avant sa correction : RSSI ;
- R-07, contrôle limité de Clarivo et de ses sous-traitants faute de droit d'audit : RSSI.

Le détail figure dans le [registre des risques](report/clarivo-hr_risk_register.md).

## Suite

Si Clarivo accepte les trois conditions, la sécurité ne s'oppose pas à la signature. La prochaine réévaluation aura lieu dans un an, comme pour tout fournisseur de niveau 1.
