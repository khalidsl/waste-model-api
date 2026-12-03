# API de classification de déchets

## Lancer l'API en local

Depuis ce dossier :

```powershell
pip install -r requirements.txt
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Le site React utilise `http://127.0.0.1:8000` par défaut. Vérifiez l'API sur
`http://127.0.0.1:8000/health`, puis envoyez une image avec :

```powershell
curl.exe -X POST -F "file=@image.jpg" http://127.0.0.1:8000/predict
```

## Hébergement

Déployez ce dossier comme service Python distinct du site React. Le `Procfile`
contient la commande de démarrage. Configurez `CORS_ORIGINS` avec l'origine du
site et `VITE_API_URL` avec l'URL publique de l'API avant de construire le site.
La valeur `*` de CORS est prévue pour le développement local ; remplacez-la en
production par l'origine exacte du site.
