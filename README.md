# cloud-native-projet — Bibliothèque en microservices

Projet du cours Cloud Integration / Cloud native (Master 1 MLSD, Université Paris Cité).
Deux microservices REST qui se parlent, conteneurisés avec Docker et déployés avec Kubernetes.

Auteur(s) : Abinaya Subramaniam, <binôme>

## 1. Objectif
Une petite bibliothèque : un catalogue de livres (`livres`) et la gestion des emprunts (`emprunts`).

## 2. Architecture
```
Client ──> Passerelle (Ingress) ──┬──> livres    (catalogue, exemplaires)
                                  └──> emprunts  ──> livres
```
| Service | Rôle | État |
|---|---|---|
| `livres` | catalogue et exemplaires disponibles | fait |
| `emprunts` | emprunter / rendre un livre, appelle `livres` | à faire |
| passerelle | une seule entrée (`/livres`, `/emprunts`) | à faire |

Technologies : Python (FastAPI), REST, Docker, Docker Hub, Kubernetes (minikube).

## 3. Avancement
- [ ] Mini application (`livres`)
- [ ] Dockerfile
- [ ] Image Docker construite et testée
- [ ] Image publiée sur Docker Hub
- [ ] Projet publié sur GitHub
- [ ] Déploiement et Service Kubernetes (minikube)
- [ ] Passerelle (Ingress)
- [ ] Deuxième service (`emprunts`) relié à `livres`

## 4. Service `livres`
Routes : `GET /livres` (`?genre=`), `GET /livres/{id}`, `POST /livres/{id}/emprunter`, `POST /livres/{id}/rendre`

Lancer en local :
    cd livres
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn main:app --port 8000
    # http://localhost:8000/docs

Docker :
    docker build -t livres-service:1 livres
    docker run -p 8000:8000 livres-service:1
    docker tag livres-service:1 TON_IDENTIFIANT/livres-service:1
    docker push TON_IDENTIFIANT/livres-service:1

Kubernetes :
    kubectl apply -f k8s/livres-deployment.yaml -f k8s/livres-service.yaml
    minikube service livres --url

## 5. Journal de travail et captures
Mettre les captures dans `docs/captures/` et les citer ici.

| Date | Ce qui a été fait | Capture |
|---|---|---|
|  |  |  |

## 6. Difficultés rencontrées
- 

## 7. Liens
- Image Docker Hub : https://hub.docker.com/r/TON_IDENTIFIANT/livres-service
