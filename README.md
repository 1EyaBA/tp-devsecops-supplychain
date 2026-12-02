# TaskBoard — dépôt de départ du TP DevSecOps

Petite application web : une API REST Flask (`/api/tasks`, `/api/weather`, `/api/health`) et une interface web servie sur `/`.

**Ce dépôt contient volontairement des failles**, conformément à l'énoncé du TP :

- une clé API écrite en dur dans le code (`app/config.py`) et présente dans l'historique Git ;
- la même clé en clair dans le manifeste Kubernetes ;
- des manifestes Kubernetes non durcis (`k8s/`) : exécution en root, mode privilégié, tag mutable `:latest`, aucune limite de ressources, aucune NetworkPolicy ;
- une image Docker qui tourne en root.

## Lancer en local

```bash
docker build -t taskboard ./app
docker run --rm -p 8080:8080 taskboard
# http://localhost:8080
```
- Démo du 02/12/2026 : changement sain
