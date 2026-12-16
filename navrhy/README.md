# Porovnanie verzií appFun

[Porovnanie A, B a C](https://joztoz.github.io/referencie/porovnanie/) umožňuje otvoriť jeden, dva alebo všetky tri návrhy a prepnúť zariadenie aj jazyk.

- [A](https://joztoz.github.io/referencie/) je pôvodná stránka v koreni repozitára. Má svoj vlastný generátor.
- [B](https://joztoz.github.io/referencie/b/) má hlavnú ukážku GhostHost a filtrovanú galériu.
- [C](https://joztoz.github.io/referencie/c/) kombinuje veľké ukážky a štatistiky s filtrami a prepínaním medzi kartami a tabuľkou.

## Úpravy B a C

Spusti v koreni repozitára `python3 navrhy/build.py` (Python 3.9 alebo novší). Príkaz zostaví slovenské aj anglické HTML v priečinkoch `b/` a `c/` a ikonu v priečinku `navrhy/`. Porovnávací nástroj je samostatný súbor `porovnanie/index.html`.

Obsah projektov pre oba návrhy je v `navrhy/content.py`, spoločné šablóny v `navrhy/build.py` a rozšírenia pre C v `navrhy/hybrid.py`. Štýly a správanie spravujú súbory `style.css`, `hybrid.css` a `app.js` v priečinku `navrhy/`. Návrhy používajú obrázky a fonty z pôvodného priečinka `assets/`. Licencia písma Inter je v súbore `Inter-OFL.txt`.

Oba návrhy aj porovnanie sú verejné. Majú značku `noindex`, aby vyhľadávače uprednostnili pôvodnú stránku.
