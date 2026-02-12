#!/usr/bin/env python3
"""
CEE Monitor - Surveillance automatique des arrêtés CEE
Exécuté via GitHub Actions (9h, 12h, 17h)
"""

import smtplib
import json
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import os

# Configuration
GMAIL_USER = os.getenv("GMAIL_USER", "sacha.sage.renovation@gmail.com")
GMAIL_PASSWORD = os.getenv("GMAIL_PASSWORD", "bxuj axes vazk lofg")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL", "contact@sage-renovation.com")

def send_email(subject, body_html):
    """Envoie un email avec le résultat du monitoring"""
    try:
        # Créer le message
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = GMAIL_USER
        msg["To"] = RECIPIENT_EMAIL
        
        # Ajouter le contenu HTML
        html_part = MIMEText(body_html, "html")
        msg.attach(html_part)
        
        # Envoyer via Gmail
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(GMAIL_USER, GMAIL_PASSWORD)
            server.sendmail(GMAIL_USER, RECIPIENT_EMAIL, msg.as_string())
        
        print(f"✅ Email envoyé avec succès à {RECIPIENT_EMAIL}")
        return True
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi de l'email: {e}")
        return False

def get_cee_updates():
    """
    Récupère les mises à jour CEE
    TODO: Intégrer l'API Legifrance PISTE
    """
    # Pour l'instant, retourner des données de test
    return {
        "IND-UT-137": {
            "title": "Isolation thermique - Parois opaques",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "status": "Modifié",
            "url": "https://www.legifrance.gouv.fr/..."
        }
    }

def main():
    """Fonction principale"""
    print(f"🕐 CEE Monitor exécuté à {datetime.now().strftime('%H:%M:%S')}")
    
    # Récupérer les mises à jour CEE
    updates = get_cee_updates()
    
    if updates:
        # Créer le contenu HTML de l'email
        html_content = f"""
        <html>
            <head>
                <meta charset="UTF-8">
                <style>
                    body {{ font-family: Arial, sans-serif; color: #333; }}
                    .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                    .header {{ background-color: #2c3e50; color: white; padding: 20px; border-radius: 5px; }}
                    .content {{ margin-top: 20px; }}
                    .cee-item {{ border: 1px solid #ddd; padding: 15px; margin: 10px 0; border-radius: 5px; }}
                    .cee-title {{ font-weight: bold; color: #2c3e50; }}
                    .cee-date {{ color: #7f8c8d; font-size: 0.9em; }}
                    .footer {{ margin-top: 20px; padding-top: 20px; border-top: 1px solid #ddd; color: #7f8c8d; font-size: 0.9em; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h2>📋 Alerte CEE - Mise à jour détectée</h2>
                        <p>Surveillance automatique des arrêtés CEE</p>
                    </div>
                    
                    <div class="content">
                        <p>Bonjour,</p>
                        <p>Une ou plusieurs mises à jour CEE ont été détectées :</p>
        """
        
        for code, info in updates.items():
            html_content += f"""
                        <div class="cee-item">
                            <div class="cee-title">{code} - {info['title']}</div>
                            <div class="cee-date">📅 {info['date']} | Status: {info['status']}</div>
                            <p><a href="{info['url']}">Voir le détail</a></p>
                        </div>
            """
        
        html_content += """
                        <p>Cordialement,<br>CEE Monitor</p>
                    </div>
                    
                    <div class="footer">
                        <p>Cet email a été généré automatiquement par CEE Monitor.</p>
                        <p>Exécution: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """</p>
                    </div>
                </div>
            </body>
        </html>
        """
        
        # Envoyer l'email
        subject = f"🔔 Alerte CEE - {len(updates)} mise(s) à jour détectée(s)"
        send_email(subject, html_content)
    else:
        print("ℹ️ Aucune mise à jour CEE détectée")

if __name__ == "__main__":
    main()
