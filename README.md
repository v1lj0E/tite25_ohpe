# Matopeli

## Tekijät ja kurssi

- **Nimi/nimet:** Topias Perälä, Viljami hauta-aho, Vili Paavola, Leevi Haapanen
- **Luokka/ryhmä:** TITE25
- **Kurssi:** Ohjelmistotuotannon perusteet

## Pelin kuvaus

Matopeli on Pythonilla ja PySide6:lla toteutettu graafinen peli. Pelaaja ohjaa
matoa ruudukossa, syö ruokaa ja yrittää välttää törmäämistä pelialueen reunoihin
ja itseensä.

Pelissä näkyy kerrallaan kolme ruokaa. Ruuan syöminen kasvattaa pistemäärää ja
madon pituutta, ja syöty ruoka ilmestyy uudelleen satunnaiseen vapaaseen
ruutuun. Peli nopeutuu aina viiden pisteen välein. Törmäyksen jälkeen pelin voi
aloittaa uudelleen.

## Käynnistäminen

Tarvitset Pythonin ja PySide6-kirjaston. Asenna riippuvuus komennolla:

```bash
pip install PySide6
```

Käynnistä peli projektikansiosta:

```bash
python matopeli.py
```

Äänitehosteet käyttävät Pythonin Windows-kohtaista `winsound`-moduulia, joten
peli on äänien osalta tarkoitettu Windowsissa suoritettavaksi.

## Ohjaus ja pelin toiminta

- Paina mitä tahansa näppäintä aloitusruudussa käynnistääksesi pelin.
- Ohjaa matoa nuolinäppäimillä.
- Syö ruokia kerätäksesi pisteitä ja kasvattaaksesi matoa.
- Vältä pelialueen reunoja ja madon omaa vartaloa.
- Game Over -tilanteessa paina muuta näppäintä kuin nuolinäppäintä
  aloittaaksesi uuden pelin.

Syömisestä kuuluu lyhyt piippaus ja Game Over -tilanteesta pidempi piippaus.
Pelin nopeus kasvaa viiden pisteen välein: ajastimen päivitysväli alkaa
300 millisekunnista ja pienenee 10 prosenttia kullakin tasolla.

## Koodin sisältö

Pelin toteutus on tiedostossa `matopeli.py`.

- `SnakeGame`-luokka rakentaa pelinäkymän, pelialueen ja ajastimen.
- `keyPressEvent` käsittelee pelin aloituksen, uudelleenaloituksen ja
  nuolinäppäimillä ohjaamisen.
- `update_game` liikuttaa matoa, tarkistaa törmäykset sekä käsittelee ruuan
  syömisen, pisteet ja äänet.
- `spawn_food` arpoo ruualle vapaan ruudun, joka ei ole madon tai muun ruuan
  käytössä.
- `print_game` piirtää madon, ruuat ja pistemäärän sekä päivittää pelin
  vaikeustasoa.
- `start_game` asettaa uuden pelin alkutilan.
- `main` luo Qt-sovelluksen ja avaa peli-ikkunan.

## Työn kulku ja commitien sisältö

Työ eteni tehtävälistan mukaisina ominaisuuksina. Commitien sisältö voidaan
kuvata seuraavasti:

1. **Pelialueen rajat:** peli päättyy, jos mato osuu reunaan tai itseensä.
2. **Ruuat ja niiden syöminen:** ruoka sijoitetaan vapaaseen ruutuun, ja
   syöty ruoka korvataan uudella.
3. **Pisteet ja kasvu:** ruuan syöminen kasvattaa pistemäärää ja madon pituutta.
4. **Aloitus ja uudelleenaloitus:** lisättiin aloitusruutu sekä mahdollisuus
   käynnistää uusi peli Game Over -tilanteen jälkeen.
5. **Vaikeustason kasvu:** peli nopeutuu viiden pisteen välein.
6. **Äänet ja värit:** lisättiin syömis- ja Game Over -piippaukset sekä vihreä
   mato ja punaiset ruuat.

Lista selittää muutosten järjestyksen ja tarkoituksen; varsinaisia
commit-tunnuksia ei ole lisätty tähän README-tiedostoon.
