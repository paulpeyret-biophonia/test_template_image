"""Exemple minimal d'image pour êter compatible dans DataPhonia.
"""
import sys
import argparse
from src.toolkit import setup_logging
import logging
import json
import os

def parse_args(args):
    # Parse arguments
    parser = argparse.ArgumentParser(description="Arguments minimums pour faire tourner une image sur DataPhonia")

    # Il faut a minima un chemin d'entrée vers les audios à traiter et un chemin de sortie pour y ranger les résultats
    parser.add_argument(
        "--i", default="example/", help="Path to input file or folder. If this is a file, --o needs to be a file too."
    )
    parser.add_argument(
        "--o", default="example/", help="Path to output file or folder. If this is a file, --i needs to be a file too."
    )

    # Arguments spéciaux pour Dataphonia ajoutés par Telescoop pour l'environnement et les paramètres
    parser.add_argument(
        "-e",
        default=None,
        help="Path to environment file for DataPhonia analysis. Defaults to None.",
    )
    parser.add_argument(
        "-c",
        default=None,
        help="Path to parameters used by DataPhonia. Defaults to None.",
    )

    return parser.parse_args(args)

def main(argv):
    
    default_param_path="./default_analysis_parameters"
    logfile_path=setup_logging()
    # Get and parse arguments
    args = parse_args(argv[1:])

    # Print des arguments présents dans le fichiers de paramètres de Dataphonia
    if args.c is not None and args.c != "" and os.path.exists(args.c):
        logging.info(f"Reading parameters from {args.c}")
        # Read parameters in json file 
        with open(args.c) as f:
            param_dict=json.load(f)
        logging.info(param_dict)
    else:
        logging.info("No parameters file provided. Using default parameters.")
        with open(default_param_path) as f:
            param_dict=json.load(f)
        logging.info(param_dict)

    # Print du fichier d'environnement pour vérifier qu'il est bien lu
    if args.e is not None:
        with open(args.e, "r") as env_file:
            env_params = env_file.readlines()
            logging.info(f"Paramètres d'environnement récupérés : {env_params}")
            env_file.close()

    # Création des fichiers de rapatriation des résultats dans la plateforme (dans cet exemple ils restent vides)
    # Prepare DataPhonia detections result files
    dp_detections = open(args.o + "/detections.csv", "w")
    dp_detections.write("audio_filename,start_time,end_time,low_freq,high_freq,label,score\n")
    dp_detections.close()

    # Prepare DataPhonia audio-file_metrics result files
    dp_audio_file_metrics = open(args.o + "/audio-file_metrics.csv", "w")
    dp_audio_file_metrics.write("audio_filename,metric,value_number,value_string\n")
    dp_audio_file_metrics.close()

    # Prepare DataPhonia results_files_index result files
    results_files_index = open(args.o + "/results_files_index.csv", "w")
    results_files_index.write("audio_filename,result_filename,category\n")
    results_files_index.write(f",{logfile_path},log\n")
    results_files_index.close()

if __name__ == "__main__":
    main(sys.argv)