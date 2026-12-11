# Advanced binary search

Exercice d'algorithmie du cursus **Holberton School – Interview Preparation**.

## Description

Recherche d'une valeur dans un tableau d'entiers trié par ordre croissant.
Contrairement à une recherche dichotomique classique, la fonction renvoie
l'index de la **première occurrence** de la valeur lorsqu'elle apparaît
plusieurs fois. Le sous-tableau parcouru est affiché à chaque découpage.

## Prototype

```c
int advanced_binary(int *array, size_t size, int value);
```

- `array` : pointeur vers le premier élément du tableau
- `size` : nombre d'éléments dans `array`
- `value` : la valeur recherchée
- Retourne l'index de la première occurrence de `value`, ou `-1` si la
  valeur est absente ou si `array` vaut `NULL`

## Algorithme

La recherche est récursive et travaille sur les bornes `left` et `right`
du sous-tableau courant :

1. On affiche le sous-tableau `[left, right]` puis on prend le milieu
   `mid = left + (right - left) / 2`.
2. Si `array[mid] == value` et que c'est la première occurrence
   (`mid == left` ou `array[mid - 1] != value`), on renvoie `mid`.
3. Si le sous-tableau ne contient plus qu'un élément, la valeur est
   absente : on renvoie `-1`.
4. Si `array[mid] >= value`, la première occurrence ne peut être qu'à
   gauche, **milieu inclus** : on cherche dans `[left, mid]`.
5. Sinon, on cherche dans `[mid + 1, right]`.

Le sous-tableau rétrécit à chaque appel, donc la récursion se termine
toujours. Une seule boucle est utilisée, pour l'affichage.

## Complexité

| Cas      | Temps       |
|----------|-------------|
| Meilleur | `O(1)`      |
| Moyen    | `O(log(n))` |
| Pire     | `O(log(n))` |

Mémoire `O(log(n))` à cause de la pile d'appels récursifs.

## Exemple

```
$ gcc -Wall -Wextra -Werror -pedantic 0-main.c 0-advanced_binary.c -o 0-advanced_binary
$ ./0-advanced_binary
Searching in array: 0, 1, 2, 5, 5, 6, 6, 7, 8, 9
Searching in array: 6, 6, 7, 8, 9
Searching in array: 8, 9
Found 8 at index: 8

Searching in array: 0, 1, 2, 5, 5, 6, 6, 7, 8, 9
Searching in array: 0, 1, 2, 5, 5
Searching in array: 5, 5
Found 5 at index: 3

Searching in array: 0, 1, 2, 5, 5, 6, 6, 7, 8, 9
Searching in array: 6, 6, 7, 8, 9
Searching in array: 8, 9
Searching in array: 9
Found 999 at index: -1
```

## Fichiers

| Fichier               | Description                                        |
|-----------------------|----------------------------------------------------|
| `search_algos.h`      | Header : prototype de `advanced_binary`            |
| `0-advanced_binary.c` | Fonction `advanced_binary` et ses fonctions utilitaires |
| `0-main.c`            | Programme de test fourni par le sujet              |

## Contraintes

- Ubuntu 14.04 LTS, `gcc 4.8.4` avec `-Wall -Werror -Wextra -pedantic`
- Style Betty (`betty-style.pl` et `betty-doc.pl`)
- Pas de variables globales, 5 fonctions maximum par fichier
- Récursion obligatoire, une seule boucle autorisée (pour l'affichage)
- Headers protégés par des include guards

## Auteur

madmeal1
