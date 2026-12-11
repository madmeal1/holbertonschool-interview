# Count it!

Exercice d'algorithmie du cursus **Holberton School – Interview Preparation**.

## Description

Fonction **récursive** qui interroge l'API Reddit, parcourt les titres de
tous les articles *hot* d'un subreddit et affiche le nombre d'occurrences
de mots-clés donnés, triés par nombre d'occurrences.

## Prototype

```python
def count_words(subreddit, word_list, after=None, counts=None)
```

- `subreddit` : nom du subreddit à interroger
- `word_list` : liste des mots-clés à compter
- `after`, `counts` : paramètres internes à la récursion (curseur de
  pagination et compteurs). La fonction s'appelle avec seulement
  `subreddit` et `word_list`.

## Règles de comptage

- Insensible à la casse : `Java`, `JAVA` et `java` sont le même mot.
- Un mot est un bloc séparé par des espaces : `javascript` ne compte pas
  pour `java`, et `java.`, `java!` ou `java_` ne comptent pas non plus.
- On compte les occurrences, pas les titres : `java java java` compte 3.
- Un mot-clé présent plusieurs fois dans `word_list` voit son total
  multiplié (`'JavA java'` affiche le double du compte de `java`).
- Affichage en minuscules, par compte décroissant, puis par ordre
  alphabétique en cas d'égalité. Les mots sans occurrence ne sont pas
  affichés.
- Subreddit invalide ou aucune correspondance : rien n'est affiché.

## Algorithme

1. Au premier appel, on crée un compteur à `0` pour chaque mot-clé
   (en minuscules).
2. On récupère une page de 100 articles via
   `https://www.reddit.com/r/<subreddit>/hot.json`, **sans suivre les
   redirections** (`allow_redirects=False`) : un subreddit invalide
   redirige vers une page de recherche, on s'arrête donc sur tout code
   différent de `200`.
3. Chaque titre est mis en minuscules puis découpé avec `split()` ;
   chaque bloc qui correspond exactement à un mot-clé incrémente son
   compteur.
4. S'il reste une page (`after` non vide), la fonction **s'appelle
   elle-même** avec ce curseur et les compteurs déjà remplis.
5. À la dernière page, on additionne les doublons de `word_list`, on trie
   par `(-compte, mot)` et on affiche les mots dont le compte est non nul.

## Exemple

```
$ ./0-main.py programming 'react python java javascript scala no_results_for_this_one'
java: 27
javascript: 20
python: 17
react: 17
scala: 4
$ ./0-main.py programming 'JavA java'
java: 54
$ ./0-main.py not_a_valid_subreddit 'python java'
$
```

Les nombres changent en permanence : les articles *hot* de Reddit évoluent.

## Fichiers

| Fichier       | Description                                 |
|---------------|---------------------------------------------|
| `0-count.py`  | Fonction récursive `count_words`            |
| `0-main.py`   | Script de test fourni par le sujet          |

## Contraintes

- Ubuntu 14.04 LTS, `python3` (3.4.3)
- Style PEP 8 (`pycodestyle` 1.7.x)
- Module `requests` pour les appels HTTP
- Pagination obligatoirement **récursive** (pas de boucle sur les pages)
- Tous les modules et fonctions sont documentés
- Tous les fichiers sont exécutables et finissent par une nouvelle ligne

## Auteur

madmeal1
