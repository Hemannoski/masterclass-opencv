import cv2

# 1. Charger l'image
image = cv2.imread("image.jpg")

# 2. Convertir en niveaux de gris
gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 3. Appliquer un flou pour réduire le bruit
flou = cv2.GaussianBlur(gris, (5, 5), 0)

# 4. Détecter les contours
contours_edges = cv2.Canny(flou, 50, 150)

# 5. Trouver les contours
contours, _ = cv2.findContours(contours_edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

# 6. Dessiner les contours sur l'image originale
cv2.drawContours(image, contours, -1, (0, 255, 0), 2)

# 7. Ajouter du texte
cv2.putText(image, "Contours detectes", (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

# 8. Afficher le resultat
cv2.imshow("Resultat", image)

# 9. Sauvegarder l'image
cv2.imwrite("resultat.jpg", image)

# 10. Attendre une touche
cv2.waitKey(0)

# 11. Fermer les fenetres
cv2.destroyAllWindows()