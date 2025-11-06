# Description

Template repo to build a docker image compatible with dataphonia.

# Install

pip install -r requirements.txt

# Template description

## Parser

Un parser qui prend a minima comme arguments : 
- --i qui est le chemin vers les fichiers d'entrée
- --o qui est le chemin vers l'endroit où sauvegarder les fichiers de sortie
- -e (obligatoire) qui est le chemin vers le fichier JSON qui contient les données d'environnement passées au calcul
- -c (optionnel, s'il y a des paramètres à passer) qui est le chemin vers le fichier de paramètres passé au calcul

Les deux blocs if qui suivent le parser servent à démontrer comment lire les fichiers -e et -c.

## Fichiers de rapatriation des résultats

Trois fichiers doivent être créés pour rapatrier les résultats sur la plateforme : 
- `results_files_index.csv` (ne peut pas être vide) : fichier qui fait le lien entre les fichiers d'entrée et les fichiers de sortie du calcul
- `detections.csv` (peut être vide) : fichier qui recense toutes les détections que l'on souhaite faire remonter à la plateforme
- `audio-file_metrics.csv` (peut être vide) : fichier qui recense toutes les métriques calculées **pour le moment sur un fichier complet** 
