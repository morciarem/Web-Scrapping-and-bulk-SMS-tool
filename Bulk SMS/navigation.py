from selenium import webdriver
import random
import time
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import sqlite3
import tkinter as tk

# Initialisation de la fenêtre Tkinter
fenetre = tk.Tk()
fenetre.geometry('400x400') # Taille de la fenêtre

# Variables globales pour stocker les informations nécessaires
message_a_envoyer = ''
numero_debut = ''
numero_fin = ''
filtre_par_domaine = []
filtre_par_proffession = []
contacts = []
f = 0

# Fonction pour détruire la fenêtre principale
def detruire_fenetre():
    fenetre.destroy() # Détruit la fenêtre principale

# Fonction pour enlever un filtre
def enlever_filtre(filtre, filtrex, x):
    global filtre_par_proffession, filtre_par_domaine 
    filtre.pack_forget() # Enlève le filtre
    filtrex.pack_forget() # Enlève le bouton 'x'
    try:
        filtre_par_domaine.remove(x) # Enlève le filtre de la liste filtre_par_domaine
    except:
        filtre_par_proffession.remove(x) # Enlève le filtre de la liste filtre_par_proffession

# Fonction pour ajouter un filtre par domaine
def filtrer_domaine(x):
    global boite_filtre, filtre_par_domaine
    filtre = tk.Button(boite_filtre, text=x) # Crée un bouton pour le filtre
    filtre.pack(side='left') # Affiche le filtre
    filtrex = tk.Button(boite_filtre, text='x', command=lambda: enlever_filtre(filtre, filtrex, x), bg='red') # Crée un bouton pour le bouton 'x'
    filtrex.pack(side='left') # Affiche le bouton 'x'
    filtre_par_domaine.append(x) # Ajoute le filtre à la liste filtre_par_domaine

# Fonction pour ajouter un filtre par profession
def filtrer_proffession(x):
    global boite_filtre, filtre_par_proffession
    filtre = tk.Button(boite_filtre, text=x) # Crée un bouton pour le filtre
    filtre.pack(side='left') # Affiche le filtre 
    filtrex = tk.Button(boite_filtre, text='x', command=lambda: enlever_filtre(filtre, filtrex, x), bg='red') # Crée un bouton pour le bouton 'x'
    filtrex.pack(side='left') # Affiche le bouton 'x'
    filtre_par_proffession.append(x) # Ajoute le filtre à la liste filtre_par_proffession

# Fonction pour filtrer par numéro de téléphone
def filtrer_numero():
    global boite_filtre, f
    button = tk.Button(boite_filtre, text='x', command=lambda: enlever_filtre_num(label1, zone_numero_de_debut, label2, zone_numero_de_fin, button), bg='red') # Crée un bouton pour le bouton 'x'
    button.pack(side='right') # Affiche le bouton 'x'

    label1 = tk.Label(boite_filtre, text='De ce numéro') # Crée un label pour le numéro de début
    label1.pack() # Affiche le label
    
    zone_numero_de_debut = tk.Entry(boite_filtre, textvariable=numero1) # Crée une zone d'entrée pour le numéro de début
    zone_numero_de_debut.pack() # Affiche la zone d'entrée

    label2 = tk.Label(boite_filtre, text='jusqu\'à ce numéro') # Crée un label pour le numéro de fin
    label2.pack() # Affiche le label

    zone_numero_de_fin = tk.Entry(boite_filtre, textvariable=numero2) # Crée une zone d'entrée pour le numéro de fin 
    zone_numero_de_fin.pack() # Affiche la zone d'entrée

    f = 1 # Met la variable f à 1 pour indiquer que le filtre est activé

# Fonction pour enlever le filtre par numéro de téléphone
def enlever_filtre_num(label1, zone_numero_de_debut, label2, zone_numero_de_fin, button):
    global f
    label1.destroy() # Enlève le label
    label2.destroy() # Enlève le label
    zone_numero_de_debut.destroy() # Enlève la zone d'entrée
    zone_numero_de_fin.destroy() # Enlève la zone d'entrée
    button.destroy() # Enlève le bouton 'x'
    f = 0   # Met la variable f à 0 pour indiquer que le filtre n'est plus activé

# Fonction pour envoyer le message
def Envoyer():
    global message_a_envoyer, numero_debut, numero_fin, contacts, fenetre
    message_a_envoyer = message_saisie.get() # Récupère le message saisi

    if f == 1: 
        numero_debut = numero1.get() # récuperer la valeur de numero_début 
        numero_fin = numero2.get() # récuperer la valeur de numero_fin
        if (numero_debut != '') and (numero_fin != ''):
            if int(numero_debut) > int(numero_fin):
                fenetre_error1()
            else:
                fenetre.destroy()  # fermer la fenêtre
                for num in range(int(numero_debut), int(numero_fin) + 1):
                    contacts.append(str(num))
                
                # Initialisation du driver Selenium
                driver = webdriver.Chrome()
                driver.get("https://messages.google.com/web/conversations")

                wait = WebDriverWait(driver, 30)
                for contact in contacts:
                    # Créer une nouvelle conversation
                    conversation = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".fab-label")))
                    conversation.click()

                    # Insérer le numéro de contact
                    search_contact = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".input")))
                    search_contact.send_keys(contact)
                    
                    # Choisir le contact
                    send_to_number = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".selector-container")))
                    send_to_number.click()
                    
                    # Écrire le message
                    zone_de_message = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "textarea.input")))
                    zone_de_message.send_keys(message_a_envoyer)

                    # Envoyer le message
                    click_on_next = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".floating-button")))
                    click_on_next.click()

                    time.sleep(random.uniform(0.1, 1))  
        else:
            fenetre_error2()
    else:
        fenetre.destroy()  # fermer la fenêtre
        cnx = sqlite3.connect('Num_DB.db')
        cur = cnx.cursor()  # pour exécuter des requêtes SQL et récupérer des résultats

        commande = "SELECT Numero FROM Numeros"
        if len(filtre_par_domaine) != 0:
            commande += " WHERE "
            for i in range(len(filtre_par_domaine) - 1):
                commande += f" Domaine = '{filtre_par_domaine[i]}' OR"
            commande += f" Domaine = '{filtre_par_domaine[-1]}'"
        if len(filtre_par_proffession) != 0:
            if len(filtre_par_domaine) != 0:
                commande += " OR"
            else:
                commande += " WHERE "
            for i in range(len(filtre_par_proffession) - 1):
                commande += f" Proffession = '{filtre_par_proffession[i]}' OR"
            commande += f" Proffession = '{filtre_par_proffession[-1]}'"

        res = cur.execute(commande)  # extraire les contacts de la base de données
        contacts = res.fetchall()  # mettre les contacts dans une liste
        cnx.close()

        if len(contacts) == 0:
            fenetre = tk.Tk()
            label = tk.Label(fenetre, text='Aucun numéro trouvé')
            label.pack()
            button_exit = tk.Button(fenetre, text='Fermer', command=detruire_fenetre)
            button_exit.pack()
            fenetre.mainloop()
        else:
            # Initialisation du driver Selenium
            driver = webdriver.Chrome()
            driver.get("https://messages.google.com/web/conversations")

            wait = WebDriverWait(driver, 30)
            for contact in contacts:
                # Créer une nouvelle conversation
                conversation = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".fab-label")))
                conversation.click()

                # Insérer le numéro de contact
                search_contact = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".input")))
                search_contact.send_keys(contact[0])
                
                # Choisir le contact
                send_to_number = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".selector-container")))
                send_to_number.click()
                
                # Écrire le message
                zone_de_message = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "textarea.input")))
                zone_de_message.send_keys(message_a_envoyer)

                # Envoyer le message
                click_on_next = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".floating-button")))
                click_on_next.click()

                time.sleep(random.uniform(0.1, 1))

# Fonction pour afficher une erreur si le premier numéro est supérieur au deuxième
def fenetre_error1():
    window_error = tk.Tk()
    error_label = tk.Label(window_error, text='Le premier numéro doit être inférieur ou égal au deuxième')
    error_label.pack()
    window_error.mainloop()

# Fonction pour afficher une erreur si les champs de numéro sont vides
def fenetre_error2():
    window_error = tk.Tk()
    error_label = tk.Label(window_error, text='Un ou les deux champs sont vides')
    error_label.pack()
    window_error.mainloop()

# Création du menu principal
mon_menu = tk.Menu(fenetre)

# Sous-menu pour les options d'envoi
option_envoi = tk.Menu(mon_menu, tearoff=0)

# Sous-sous-menu pour les filtres
tire_par = tk.Menu(option_envoi, tearoff=0)

# Sous-sous-sous-menus pour les professions
profession = tk.Menu(tire_par, tearoff=0)
profession.add_command(label='Médecins', command=lambda: filtrer_proffession('Médecin'))
profession.add_command(label='Pharmacien', command=lambda: filtrer_proffession('Pharmacien'))
profession.add_command(label='Développeur', command=lambda: filtrer_proffession('Développeur'))

# Sous-sous-sous-menus pour les domaines
domaine = tk.Menu(tire_par, tearoff=0)
domaine.add_command(label='Médical', command=lambda: filtrer_domaine('Médical'))
domaine.add_command(label='Télécommunication', command=lambda: filtrer_domaine('Télécommunication'))
domaine.add_command(label='Financier', command=lambda: filtrer_domaine('Financier'))

# Sous-sous-sous-menu pour les numéros
numero = tk.Menu(tire_par, tearoff=0)
numero.add_command(label='Intervale', command=filtrer_numero)
numero.add_command(label='Pharmacien')
numero.add_command(label='Développeur')

# Ajout des sous-menus au menu principal
mon_menu.add_cascade(label='Option d\'envoi', menu=option_envoi)
option_envoi.add_cascade(label='Tiré par', menu=tire_par)
tire_par.add_cascade(label='Profession', menu=profession)
tire_par.add_cascade(label='Domaine d\'activité', menu=domaine)
tire_par.add_command(label='Numéro de téléphone', command=filtrer_numero)

# Configuration du menu principal
fenetre.config(menu=mon_menu)

# Variables pour les champs de saisie
message_saisie = tk.StringVar()
numero1 = tk.StringVar()
numero2 = tk.StringVar()

# Boîte pour afficher les filtres
boite_filtre = tk.Frame(fenetre, bg='yellow')
boite_filtre.pack()

# Label et zone de saisie pour le message
label = tk.Label(fenetre, text='Saisir votre message à envoyer')
label.pack()
zone_de_saisir = tk.Entry(fenetre, textvariable=message_saisie)
zone_de_saisir.pack()

# Bouton pour envoyer le message
button_envoie = tk.Button(fenetre, text='Envoyer', command=Envoyer)
button_envoie.pack()

# Boucle principale de l'interface Tkinter
fenetre.mainloop()
