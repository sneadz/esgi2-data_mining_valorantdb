import json
import sqlite3
import os
from pathlib import Path

def create_db():
    db_name = "valorant.db"
    clean_data_dir = Path("data/clean")
    
    # Connexion à la base de données (crée le fichier s'il n'existe pas)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    print(f"Création de la base de données {db_name}...")
    
    # Parcourir les fichiers JSON dans data/clean
    for json_file in clean_data_dir.glob("*_clean.json"):
        table_name = json_file.name.replace("_clean.json", "")
        print(f"Traitement de la table : {table_name}...")
        
        with open(json_file, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError as e:
                print(f"Erreur lors de la lecture de {json_file}: {e}")
                continue
                
        if not data:
            print(f"Le fichier {json_file} est vide, passage au suivant.")
            continue
            
        # On suppose que c'est une liste d'objets
        if isinstance(data, list) and len(data) > 0:
            # Récupérer les colonnes à partir du premier élément
            columns = list(data[0].keys())
            
            # Créer la table
            # On utilise TEXT pour simplifier, SQLite gère bien le typage dynamique
            cols_def = ", ".join([f'"{col}" TEXT' for col in columns])
            cursor.execute(f"DROP TABLE IF EXISTS {table_name}")
            cursor.execute(f"CREATE TABLE {table_name} ({cols_def})")
            
            # Insérer les données
            placeholders = ", ".join(["?" for _ in columns])
            insert_sql = f"INSERT INTO {table_name} ({', '.join([f'\"{c}\"' for c in columns])}) VALUES ({placeholders})"
            
            # Préparer les données pour l'insertion en masse
            rows_to_insert = []
            
            # Charger les données brutes correspondantes pour les images si nécessaire
            raw_data_map = {}
            if table_name in ["agents", "maps", "teams"]:
                raw_path = Path(f"data/raw/{table_name}.json")
                if raw_path.exists():
                    with open(raw_path, 'r', encoding='utf-8') as rf:
                        raw_list = json.load(rf)
                        img_key = "portrait_url" if table_name == "agents" else "image_url"
                        raw_data_map = {item["id"]: item.get(img_key) for item in raw_list if "id" in item}

            # Si on a des images, ajouter la colonne image_url si elle n'existe pas
            if raw_data_map:
                if "image_url" not in columns:
                    columns.append("image_url")
                    # On doit recréer la table avec la nouvelle colonne
                    cols_def = ", ".join([f'"{col}" TEXT' for col in columns])
                    cursor.execute(f"DROP TABLE IF EXISTS {table_name}")
                    cursor.execute(f"CREATE TABLE {table_name} ({cols_def})")
                    # Mettre à jour insert_sql
                    placeholders = ", ".join(["?" for _ in columns])
                    insert_sql = f"INSERT INTO {table_name} ({', '.join([f'\"{c}\"' for c in columns])}) VALUES ({placeholders})"

            for item in data:
                row = []
                # Ajouter l'image si applicable
                if raw_data_map:
                    id_key = f"{table_name[:-1]}_id" if table_name != "matches" else "match_id"
                    # Correction pour agents et maps qui utilisent agent_id et map_id
                    item_id = item.get(id_key)
                    item["image_url"] = raw_data_map.get(item_id)

                for col in columns:
                    val = item.get(col)
                    # Convertir les listes/dicts en string JSON si nécessaire
                    if isinstance(val, (dict, list)):
                        row.append(json.dumps(val))
                    else:
                        row.append(val)
                rows_to_insert.append(tuple(row))
            
            cursor.executemany(insert_sql, rows_to_insert)
            print(f"  -> {len(rows_to_insert)} lignes insérées dans {table_name}.")
            
    conn.commit()
    conn.close()
    print("Base de données créée avec succès !")

if __name__ == "__main__":
    create_db()
