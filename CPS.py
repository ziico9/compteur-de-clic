import tkinter as tk

def incrementer():
    global compteur
    compteur += 1
    label_compteur.config(text=f"Clics : {compteur}")

def reinitialiser():
    global compteur
    compteur = 0
    label_compteur.config(text=f"Clics : {compteur}")

compteur = 0

fenetre = tk.Tk()
fenetre.title("Compteur")
fenetre.geometry("300x200")
fenetre.eval('tk::PlaceWindow . center') 

label_compteur = tk.Label(fenetre, text="Clics : 0", font=("Arial", 24))
label_compteur.pack(pady=20)

bouton_clique = tk.Button(fenetre, text="Cliquez-moi !", font=("Arial", 14), command=incrementer, bg="lightblue")
bouton_clique.pack(pady=5)

bouton_reset = tk.Button(fenetre, text="Réinitialiser", font=("Arial", 10), command=reinitialiser)
bouton_reset.pack(pady=10)

fenetre.mainloop()