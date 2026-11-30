
import torch
import torch.nn as nn
import torch.optim as optim
import numpy
import random
import os

class FarmerAI(nn.Module):
    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(           # création du réseau de neurones
            nn.Linear(2, 16),                    # 2 paramettres en entrée (tuile fermier, tuile joueur), avec 8 neurones par couche
            nn.ReLU(),                          # fonction d'activation (faible compréhension de ce que cela veut vraiment dire)
            nn.Linear(16, 4)                     # 4 parramettres en sortie  (haut, bas, gauche, droite)
        )



    def forward(self, situation):
        """Permet de faire passer les informations dans le réseau de neurones construit précédemment"""
        return self.network(situation)              


AI = FarmerAI()         # On crée un réseau de neurone
if os.path.exists("farmer_model.pth"):
    AI.load_state_dict(torch.load("farmer_model.pth", weights_only=True))
    print("Ancienne IA chargée !")
else:
    print("Nouvelle IA créée !")

loss_function = nn.CrossEntropyLoss()       # Permet de mesurer les erreurs


optimizer = optim.Adam(AI.parameters(), lr=0.01)        # Corrige les poids du réseau, change les relations entre neurones

print("Voici les reglages actuels du réseau de neurones : ")
print(AI.network[0].weight)
# CREATION DE LA BOUCLE D'APPRENTISSAGE :

for i in range(10):

    # création des situations de jeu
    farmer_pos = float(random.randint(1, 194))
    player_pos = float(random.randint(0, 194))

    print("Tuile du fermier : " ,farmer_pos)
    print("Tuile du joueur : ", player_pos)
    situation = torch.tensor([farmer_pos, player_pos])

    # Prédiction de l'IA
    resultat = AI(situation)

    # Affichage de la prédiction
    print("Résultat :", resultat)

    deplacement = torch.argmax(resultat).item()                 # On prend la sortie avec le pourcentage le plus haut.
    liste_deplacement = ["haut", "bas", "gauche", "droite"]
    print("Déplacement choisi :", liste_deplacement[deplacement])


    bonne_reponse = int(input("Quel était le bon déplacement ? "))

    # Calcul de l'erreur
    bonne_reponse = torch.tensor([bonne_reponse])

    erreur = loss_function(resultat.unsqueeze(0), bonne_reponse)            # calcule à quel point la prédiction est éloignée de la réponse réelle, en attendant une unique réponse d'une unique situation

    # Correction du réseau  
    optimizer.zero_grad()           # remet a 0 la manière de changer les poids
    erreur.backward()               # calcule comment corriger le réseau, comment l'adapter
    optimizer.step()                # corrige les poids du réseau 

    print("Erreur :", erreur.item())
    print("IA corrigée !")

# Enregistrement des coefficients de l'IA

torch.save(AI.state_dict(), "farmer_model.pth")
print("Coefficients entre neurones sauvegardés avec succès.")