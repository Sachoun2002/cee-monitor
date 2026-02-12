# CEE Monitor 🔔

Système de surveillance automatique des arrêtés CEE (Certificats d'Économie d'Énergie) avec notifications par email.

## 📋 Fonctionnalités

- ✅ **Surveillance automatique** : Vérifie les mises à jour CEE 3 fois par jour
- ✅ **Notifications par email** : Reçoit les alertes directement dans votre boîte mail
- ✅ **Exécution programmée** : 9h00, 12h00, 17h00 (heure locale)
- ✅ **Gratuit** : Utilise GitHub Actions (100% gratuit)
- ✅ **Sans maintenance** : Fonctionne 24/7 sans intervention

## 🕐 Horaires d'exécution

Le script s'exécute automatiquement à :
- **09:00** (matin)
- **12:00** (midi)
- **17:00** (soir)

## 🔧 Configuration

### Secrets GitHub

Pour que le système fonctionne, vous devez configurer les secrets GitHub :

1. Allez sur votre repository GitHub
2. Settings → Secrets and variables → Actions
3. Créez les secrets suivants :

| Secret | Valeur |
|--------|--------|
| `GMAIL_USER` | sacha.sage.renovation@gmail.com |
| `GMAIL_PASSWORD` | bxuj axes vazk lofg |
| `RECIPIENT_EMAIL` | contact@sage-renovation.com |

### Activation du workflow

Le workflow est activé automatiquement. Pour tester :

1. Allez sur l'onglet **Actions** de votre repository
2. Sélectionnez **CEE Monitor**
3. Cliquez sur **Run workflow**

## 📊 Résultats

Chaque exécution génère un email avec :
- 📅 Date de détection
- 📋 Code de l'arrêté (ex: IND-UT-137)
- 📝 Titre et description
- 🔗 Lien vers le détail

## 🔄 Intégration API Legifrance

Le script est prêt à être intégré avec l'API Legifrance PISTE :
- API Key : `dbea6059-7975-4da1-94c3-1f582434eabf`
- Client ID OAuth : `83715963-ad2e-4059-8f19-2b9f1eb3c568`
- Endpoint : `https://sandbox-api.piste.gouv.fr/dila/legifrance/lf-engine-app`

## 📝 Logs

Vous pouvez consulter les logs d'exécution dans l'onglet **Actions** → **CEE Monitor** → Sélectionner une exécution

## 🆘 Dépannage

### L'email n'est pas reçu
- Vérifiez que les secrets GitHub sont correctement configurés
- Vérifiez le dossier spam/indésirables
- Vérifiez les logs dans l'onglet Actions

### Le workflow ne s'exécute pas
- Vérifiez que GitHub Actions est activé dans Settings
- Vérifiez que le fichier `.github/workflows/cee-monitor.yml` existe

## 📞 Support

Pour toute question ou problème, consultez les logs GitHub Actions.

---

**Créé par** : Manus  
**Date** : 12 février 2026  
**Version** : 1.0.0
