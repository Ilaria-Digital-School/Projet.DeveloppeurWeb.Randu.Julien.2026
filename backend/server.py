#server.py concerne la partie du bloc 2 back-end sans framework
#server.py relates to the part of Block 2 concerning back-end development without a framework.

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from decimal import Decimal
from urllib.parse import parse_qs, urlsplit
import mysql.connector

import hotel
import chambre
import utilisateur
import reservation
import securite

#permet de convertir le prix et les dates / #allows for the conversion of the price and dates
def convertir_json(valeur):
    if isinstance(valeur, Decimal):
        return float(valeur)
    return str(valeur)

class ResaHotelServer(BaseHTTPRequestHandler):
    def repondre(self, statusCode, contenu):
        corps = json.dumps(contenu, default=convertir_json).encode("utf-8")
        self.send_response(statusCode)
        self.send_header("content-Type", "application/json; charset=utf-8")
        self.send_header("content-length", str(len(corps)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(corps)
        
    def lire_json(self):
        taille = int(self.headers.get("Content-Length", 0))
        if taille == 0:
            return None
        try:
            donnees = json.loads(self.rfile.read(taille))
        except json.JSONDecodeError:
            return None
        if not isinstance(donnees, dict):
            return None
        return donnees
    
    def traiter(self):
        methode = self.command
        chemin = self.path.split("?")[0]
        morceaux = [ m for m in chemin.split("/") if m != ""] #morceaux = morceaux de l'URL ecrit sur Postman. / #segments = segments of the URL as written in Postman.
        #("/") permet de prendre en compte la séparation ("/") / #("/") allows for the split ("/")
        
        try:
            demandeur, refus = securite.controler_acces(
                methode, morceaux, self.headers.get("Authorization")
            )
            if refus is not None:
                self.repondre(refus[0], refus[1])
                return
             
         #Concerne le module hotel.py / Relates to the hotel.py module
            if morceaux == []:
                statusCode, contenu = 200, {"message": "Bienvenue sur ResaHotel.com"}
                
            elif morceaux == ["hotels"] and methode == "GET":
                statusCode, contenu = hotel.lister_hotels()

            elif morceaux == ["mes-hotels"] and methode == "GET":
                statusCode, contenu = hotel.mes_hotels(demandeur)
                
            elif morceaux == ["hotels"] and methode == "POST":
                statusCode, contenu = hotel.creer_hotel(self.lire_json(), demandeur)
                
            elif len(morceaux) == 2 and morceaux [0] == "hotels" and methode == "GET":
                statusCode, contenu = hotel.un_hotel(morceaux[1])
                
            elif len(morceaux) == 2 and morceaux [0] == "hotels" and methode == "PUT":
                statusCode, contenu = hotel.modifier_hotel(morceaux[1], self.lire_json(), True)
                
            elif len(morceaux) == 2 and morceaux [0] == "hotels" and methode == "PATCH":
                statusCode, contenu = hotel.modifier_hotel(morceaux[1], self.lire_json(), False)
                
            elif len(morceaux) == 2 and morceaux [0] == "hotels" and methode == "DELETE":
                statusCode, contenu = hotel.supprimer_hotel(morceaux[1])
                
            #Concerne la page chambre.py / Relates to the chambre.py page
                   
            elif morceaux == ["chambres"] and methode == "GET":
                            statusCode, contenu = chambre.lister_chambre()
                            
            elif morceaux == ["chambres"] and methode == "POST":
                            statusCode, contenu = chambre.creer_chambre(self.lire_json(), demandeur)
                            
            elif len(morceaux) == 2 and morceaux [0] == "chambres" and methode == "GET":
                            statusCode, contenu = chambre.chambre_hotel(morceaux[1])
                            
            elif len(morceaux) == 3 and morceaux [0] == "chambres" and methode == "GET":
                            statusCode, contenu = chambre.une_chambre(morceaux[1], morceaux[2])
                            
            elif len(morceaux) == 3 and morceaux [0] == "chambres" and methode == "PUT":
                            statusCode, contenu = chambre.modifier_chambre(morceaux[1], morceaux[2], self.lire_json(), True)
                            
            elif len(morceaux) == 3 and morceaux [0] == "chambres" and methode == "PATCH":
                            statusCode, contenu = chambre.modifier_chambre(morceaux[1], morceaux[2], self.lire_json(), False)
                            
            elif len(morceaux) == 3 and morceaux [0] == "chambres" and methode == "DELETE":
                            statusCode, contenu = chambre.supprimer_chambre(morceaux[1], morceaux[2])
                            
            #Concerne la page réservation / Relates to the reservation page

            #Route publique pour afficher les périodes occupées d'une chambre.
            #Public route for displaying a room's occupied periods.
            elif len(morceaux) == 3 and morceaux[0] == "disponibilites" and methode == "GET":
                            parametres = parse_qs(urlsplit(self.path).query)
                            debut = parametres.get("debut", [None])[0]
                            fin = parametres.get("fin", [None])[0]
                            statusCode, contenu = reservation.disponibilites_chambre(
                                morceaux[1], morceaux[2], debut, fin
                            )
            
            elif morceaux == ["reservations"] and methode == "GET":
                            statusCode, contenu = reservation.lister_reservation(demandeur)
                                        
            elif morceaux == ["reservations"] and methode == "POST":
                            statusCode, contenu = reservation.creer_reservation(self.lire_json(), demandeur)
                                        
            elif len(morceaux) == 2 and morceaux [0] == "reservations" and methode == "GET":
                            statusCode, contenu = reservation.une_reservation(morceaux[1], demandeur)
                                        
            elif len(morceaux) == 2 and morceaux [0] == "reservations" and methode == "PUT":
                            statusCode, contenu = reservation.modifier_reservation(morceaux[1], self.lire_json(), True, demandeur)
                                        
            elif len(morceaux) == 2 and morceaux [0] == "reservations" and methode == "PATCH":
                            statusCode, contenu = reservation.modifier_reservation(morceaux[1], self.lire_json(), False, demandeur)
                                        
            elif len(morceaux) == 2 and morceaux [0] == "reservations" and methode == "DELETE":
                            statusCode, contenu = reservation.supprimer_reservation(morceaux[1], demandeur)
                            
            #Inscriptions / Connexion
            
            elif morceaux == ["inscription"] and methode == "POST":
                statusCode, contenu = utilisateur.inscrire(self.lire_json())
                                                    
            elif morceaux == ["connexion"] and methode == "POST":
                statusCode, contenu = utilisateur.connecter(self.lire_json())

            elif morceaux == ["profil"] and methode == "GET":
                statusCode, contenu = utilisateur.un_profil(demandeur)

            elif morceaux == ["profil"] and methode == "PATCH":
                statusCode, contenu = utilisateur.modifier_profil(demandeur, self.lire_json())

            elif morceaux == ["profil"] and methode == "DELETE":
                statusCode, contenu = utilisateur.supprimer_compte(demandeur, self.lire_json())
                
            #permet de lister les utilisateurs
            elif morceaux == ["utilisateurs"] and methode == "GET":
                statusCode, contenu = utilisateur.lister_utilisateurs()
            
            else:
                statusCode, contenu = 404, {"error":"Route Inconnue"}
                
        except mysql.connector.Error as erreur:
            print("Erreur MySQL :", erreur)
            statusCode, contenu = 500, {"error" : "Erreur de Base de Données"}
            
        except Exception as erreur:
            print("Erreur Serveur :", repr(erreur))
            statusCode, contenu = 500, {"error": "Erreur du serveur"}
            
        self.repondre(statusCode, contenu)
        
    def do_GET(self):
        self.traiter()
        
    def do_POST(self):
            self.traiter()
            
    def do_PUT(self):
            self.traiter()
            
    def do_PATCH(self):
            self.traiter()
            
    def do_DELETE(self):
            self.traiter()
            
            
    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, PATCH, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()
        
if __name__ == "__main__":
    # if not securite.PROTECTION_ACTIVATE:
    #     print("Attention : protection et jeton desactiver !")
    serveur= HTTPServer(("localhost", 8000), ResaHotelServer)
    print("Serveur ResaHotel démarré sur http://localhost:8000")
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nServeur arrêté")
    finally:
        serveur.server_close()        
        

                