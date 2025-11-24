from PIL import Image

def cacher_image(pix_visible, pix_invisible, mode):
    """Prend en paramètres :
    - 2 matrices de pixels pix_visible et  pix_invisible de mêmes dimensions et profondeur
    - mode de type str pour désigner la  profondeur de l'image  ('L' ou 'RGB')
    Retourne une matrice de pixels pix_but de mêmes dimensions et profondeur que pix_visible
    l'ecriture binaire d'une composante de pix_but[y][x] est constituée ainsi !
    5 bits de poids forts =  5 bits de poids fort de la composante de pix_visible[y][x]
    3 bits de poids faible =  3 bits de poids fort de la composante de pix_invisible[y][x]
    """
    masque = (255 >> (8 - 5)) << (8 - 5)  
    pix_but = [row[:] for row in pix_visible]
    for y in range(len(pix_visible)):
        for x in range(len(pix_visible[y])):
            visible = pix_visible[y][x]
            invisible = pix_invisible[y][x]
            pixel = [(visible[i] & masque) | ((invisible[i] >> 5) & 0b00000111) for i in range(len(visible))]
            pix_but[y][x] = pixel

    return pix_but


def extraire_image(pix, mode, nbits ):
    """Prend en paramètres :
    - pix qui est 1 matrice de pixels 
    - mode de type str pour désigner la  profondeur de l'image  ('L' ou 'RGB')
    - nbits
    Retourne une matrice de pixels pix_but de mêmes dimensions et profondeur que pix
    Les 3 bits de poids forts d'une composante de pix_but[y][x] 
    sont les 3 bits de poids faible de pix[y][x]
    """
    masque = (1 << nbits) - 1  
    pix_but = [row[:] for row in pix]

    for y in range(len(pix)):
        for x in range(len(pix[y])):
            pix_but[y][x] = [(pixel & masque) << (8 - nbits) for pixel in pix[y][x]]

    return pix_but

# Pour cacher l'image A dans l'image B
image_cache = Image.open("femme.png") # ouverture du fichier image "image_exemple.png" qui doit être dans le même dossier
pixels_cache = image_cache.getdata() 
width, height = image_cache.size
pix_image_c = [[list(pixels_cache[i * width + j]) for j in range(width)] for i in range(height)] # Permet de créer une liste de listes comme voulu
image_visible = Image.open("cypres.png") # ouverture du fichier image "image_exemple.png" qui doit être dans le même dossier
pixels_visible = image_visible.getdata() 
width_vi, height_vi = image_visible.size
pix_image_v = [[list(pixels_visible[i * width_vi + j]) for j in range(width_vi)] for i in range(height_vi)] # Permet de créer une liste de listes comme voulu
pix_but = cacher_image(pix_image_v, pix_image_c, image_cache.mode)
nv_image = Image.new(image_visible.mode, image_cache.size)
nv_pixels = [tuple(pixel) for ligne in pix_but for pixel in ligne]
nv_image.putdata(nv_pixels)
nv_image.show()
nv_image.save("nv_image.png")

# Interface pour extraire l'image cachée de l'image visible
image_cache1 = Image.open("nv_image.png")
pixels_caches = image_cache1.getdata()
width_c, height_c = image_cache1.size
pix_image_cache = [[list(pixels_caches[i * width_c + j]) for j in range(width_c)] for i in range(height_c)] # Permet de créer une liste de listes comme voulu
pix_extraite = extraire_image(pix_image_cache, image_cache1.mode, nbits=3)
nv_image_extrait = Image.new(image_cache1.mode, image_cache1.size)
nv_pixels_extraits = [tuple(pixel) for ligne in pix_extraite for pixel in ligne] # Permet de convertir les pixels dans le format necessaire pour appeler putdata
nv_image_extrait.putdata(nv_pixels_extraits)
nv_image_extrait.show()
nv_image_extrait.save("image_extraite.png")



