# Diagnostic des feuilles d'olivier

## Problème
Aider à décider s'il faut traiter un olivier, et contre quoi, à partir d'une photo de feuille.

## Démo
https://olive-leaf-disease-lwzmynpgcxyvunbla5mappd.streamlit.app/

## Équipe
- Aicha Dghim
- Chaima Balti
- Meniar Riahi
- Feres Cherni
- Yasmine Ahmed
- Yesmine Arfa

## Données
3 400 images (saine, Aculus olearius, œil de paon), Sinan Uğuz :
https://github.com/sinanuguz/CNN_olive_dataset
Aucune licence repérée dans le dépôt.

## Résultats sur le jeu de test
| Modèle | Accuracy | F1 macro |
|---|---|---|
| ANN | 42,4 % | 0,27 |
| ANN avec poids de classes | 34,6 % | 0,31 |
| CNN | 82,4 % | 0,82 |
| MobileNetV2 | 92,2 % | 0,92 |

## Exécution
Notebooks : ouvrir dans Google Colab avec un GPU et exécuter dans l'ordre.

Application en local :

    pip install -r app/requirements.txt
    streamlit run app/app.py

## Limites
Trois classes, photos sur fond clair collectées en Turquie, modèle non validé sur des oliviers tunisiens.
