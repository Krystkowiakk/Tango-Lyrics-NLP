# Tango through its lyrics, 1905–2016

![A cartoon tango orchestra with a singer in a red dress](cover.jpg)

**A multilingual language model reads 3,989 dated tango songs (tangos, valses, which are tango waltzes, and
milongas, a faster tango rhythm) and groups them into 16 topics in four families. Since 1960, tango sings less of
sorrow and more of Buenos Aires, of the open sky and of tango itself. A ban on slang on Argentine radio, 1943–1949,
left a fingerprint: in the songs of its first years, vos, the Buenos Aires word for "you", fell by two-thirds, and
lunfardo, the slang of Buenos Aires, already rare since the mid-1930s, almost vanished. Some singers stand out more than any orchestra: compared with recordings
of the same years, Echagüe sang 30 more songs in 100 about street life, and Morán 33 more about heartbreak.**

Metis project 5 of 7 · natural language processing · sentence embeddings (multilingual-e5-large-instruct),
k-means, bootstrap and permutation tests · pandas, scikit-learn, matplotlib

## The goal

To find out, with numbers, what tango lyrics talk about, how that changed from the first tangos to the 21st century,
and what each orchestra's singers, each singer and each lyricist sang or wrote about. It is written for tango DJs,
musicians and listeners who want to know the songs behind the dance. Three questions:

1. What do tango lyrics talk about, and in what proportions?
2. How did that change: from the cabaret tangos of the 1920s, through the golden age and the radio censorship of the
   1940s, to the tangos written up to 2016?
3. What did the singers of the orchestras still played at milongas sing about, and how do lyricists differ?

## Tango in brief

- **Tango** is the music and dance of Buenos Aires (Argentina) and Montevideo (Uruguay), born around 1900. Its first
  songs were light verses; from 1917 a tango song tells a story, usually in the first person, usually by a man.
- It has three rhythms: the **tango** itself; the **vals**, a tango waltz in three beats; and the **milonga**, a
  faster, playful dance in two beats. A milonga is also a social dance evening.
- In the **golden age**, about 1935 to 1955, dance orchestras known by their leader's name (D'Arienzo, Troilo, Di
  Sarli and others) recorded with a few singers each. Their recordings are what tango DJs still play at milongas, in
  **tandas**, sets of three or four songs.
- **Lunfardo** is the slang of Buenos Aires, born among immigrants and the urban poor, with many words from Italian:
  mina (woman), laburo (work), bacán (rich man), gil (fool).
- **Vos** is the Buenos Aires word for "you" (vos sos, "you are"), where most Spanish says **tú** (tú eres).
- Other words that recur: **barrio** (neighbourhood), **arrabal** (the poor outskirts), **porteño** (from Buenos
  Aires, the port city), **bandoneón** (the button accordion of tango).

The charts give every Spanish word they show an English meaning, and mark lunfardo words with an asterisk.

## Data and method

| | |
|---|---|
| Data | El Recodo, a tango discography: a scrape of 13,300 recording pages, with the orchestra, singer, lyricist, date and, for 6,811 of them, the lyrics. Todo Tango, a tango encyclopedia: 4,909 tangos, valses and milongas with lyrics, the lyricist and often the year. Both shared on GitHub by gefero in 2019. Lunfardo words from the Spanish Wiktionary |
| Songs | recordings with the same lyrics are one song; a Todo Tango song with the same title and genre and at least 30% of the same words is the same song. A song's year is the earliest of its Todo Tango year and its first recording with a singer. Songs without a year are left out: 3,989 remain, 2,866 from El Recodo and 1,123 that only Todo Tango has |
| One way of writing | Todo Tango writes lyrics in lower case and without accents, El Recodo doesn't, and nearly all modern songs come from Todo Tango. So every song is put in one form (lower case, no accents or punctuation, a verse per line) before the model reads it, so that it can't tell modern songs by their spelling. Labels such as "estribillo" (chorus) and notes about prizes are removed |
| Embeddings | multilingual-e5-large-instruct, an open model that reads Spanish, with the instruction "Identify the main theme of these tango song lyrics": 1,024 numbers per song, close for songs with close meanings |
| Topics | PCA to 50 dimensions, then k-means, which puts each song in the group with the nearest centre. The number of topics is chosen by stability: from 14 to 30, the grouping is repeated from five other random starts and on ten samples of 80% of the songs, and 16 topics agree best with themselves (adjusted Rand index 0.59). Each topic is named from its typical songs and its distinctive words, by the weighted log-odds ratio of Monroe, Colaresi and Quinn (2008); topics are grouped into families by the closeness of their centres |
| Ways of speaking | lunfardo words per 1,000 words, and whether a song uses vos (vos, sos, tenés…) or tú (ti, contigo, eres, tienes…), counted on their own |
| Uncertainty | songs by one lyricist aren't independent, and a few writers dominate the modern songs, so intervals resample lyricists (a cluster bootstrap). The censorship is checked with permutation tests and a placebo test over every three-year window from 1928 to 1958. Orchestras and singers are compared with random sets of recordings from the same years |
| Lyrics | copyrighted, so they are not in this repository; the notebook shows only statistics, single words and song titles |

## Results

![16 topics in four families, and their distinctive words](figures/topics.png)

- **What tango sings about.** Heartbreak and loss make up 32% of the songs; tango, the city and beyond 31%; love and
  tenderness 18%; street life 18%. The largest single topics are hurt and forgiveness, sorrow and tears, and lost
  love, with about 9% of the songs each.

![What modern tango sings about more and less](figures/classic-modern.png)

![The four families of topics, period by period](figures/families-over-time.png)

- **Modern tango turned from sorrow to the city.** Heartbreak and loss peak in the 1940s, at 39% of the songs, and
  fall to 15% from 2000 on, while tango, the city and beyond grows to 53%. From 1960 on, the topic sorrow and tears
  falls from 11% of the songs to 3%, and hurt and forgiveness from 11% to 5%. Buenos Aires and its barrios grows from
  3% to 10%, sky, sea and roads from 5% to 11%, hard times and street wisdom from 4% to 9%, and songs about the tango
  itself from 6% to 9%. Songs that name Buenos Aires itself grow from 1–4% to about 10%.

![Lunfardo and vos in new songs, year by year, with the radio ban of 1943–1949](figures/censorship.png)

- **The censors' fingerprint.** After the coup of June 1943, radio banned lunfardo, allusions to drink and, by Todo
  Tango's account, voseo (saying vos)
  ([Manus](https://www.todotango.com/english/history/chronicle/169/Cambalache-%C2%ABand-in-2000-too%C2%BB-Cambalache-and-the-censored-lyrics/));
  the ban was lifted after tango authors led by Homero Manzi met President Perón on 25 March 1949
  ([Belmaña](https://www.todotango.com/english/history/chronicle/123/Los-mareados-Los-mareados/)). Vos is in 23% of the songs of 1938–1942 and in 8% of those of 1943–1945, and lunfardo
  falls from 0.84 to 0.15 words per 1,000. Lunfardo recovers from 1946; vos stays low until 1949, while tú rises from
  13% to 23% of the songs of 1946–1948. Of all three-year windows from 1928 to 1958, the two largest drops in vos
  start in 1944 and 1943. Lunfardo had fallen most in the mid-1930s, before the ban.

![Eight groups of words, period by period](figures/word-groups.png)

![Words each period uses clearly more often than the others](figures/period-words.png)

- **Small words, big changes.** Each period has its own words: the cabaret and its lunfardo up to 1929; grey,
  shadow and farewell in the 1940s; memory, skin and embrace from 2000 on. Champagne is in 7% of the songs up to 1929
  and in under 2% from the 1930s on; the mother is in 14% of the songs up to 1929 and in 3% of those from 2000 on; the
  knife falls from 4% to 1%. Rain, drizzle and fog grow from 1% to 12%, grey from 2% to 10%, the moon from 5% to 12%,
  and the word tango itself from 14% to 24%.
- **Each genre speaks its own way.** Valses say tú, the "you" of most Spanish (36% of them), far more than vos, the
  Buenos Aires "you" (9%), and nearly half of the valses are love songs. Tangos and milongas say vos (27% and 21%)
  more than tú (13% and 4%), and milongas sing mostly of the dance, the city and street life. Street life is told in
  lunfardo: 6.5 words per 1,000 in that family, against 0.4 in the love and tenderness family.

![How each singer's songs differ from recordings of the same years](figures/singers.png)

- **Some singers stand out more than any orchestra.** Of every 100 recordings by Echagüe, 30 more are about street
  life than in other recordings of the same years; Bustos has 23 more and Julio Sosa 16. Morán sang 33 more songs in
  100 about heartbreak. No orchestra's gap passes 14: Troilo's and D'Agostino's singers sang 13 to 14 more songs in 100 about
  tango and the city, and Enrique Rodríguez's 12 more about street life. Julio Sosa, Echagüe and Fiorentino sang more
  lunfardo than their years would give. Iriarte sang none, but his years, under the ban, would give only 0.5 words
  per 1,000.

![Who writes about the same things](figures/lyricists.png)

- **Lyricists form groups by subject.** A lyricist writes a song's words, and the tree joins those who write about
  similar things. The street writers (Celedonio Flores, Manuel Romero, Enrique Dizeo) form one group, the romantic
  writers (José María Contursi, Carlos Bahr, Luis Rubistein) another, and a third joins the poets of the 1940s,
  Homero Manzi and Cátulo Castillo, with the modern writers (Horacio Ferrer, Marta Pizzo, Nelson Pilosof). Judging by first names, women wrote under 2% of the songs
  up to 1959 and 136 of the 298 songs from 2000 on, 61 of them by Marta Pizzo.

![Well-known classics that read as modern, and modern songs in the old style](figures/ahead-of-time.png)

- **Songs ahead of their time.** A model trained on the other songs tells modern from classic songs by meaning alone
  (AUC 0.83: in 83 of 100 pairs, the modern song gets the higher score; a coin toss would score 0.5). Among the
  well-known classics, those with 8 or more recordings, it gives "A media luz" (1924) a 75% chance of being modern,
  "Paciencia" (1937) 61% and "Cambalache" (1934) 43%, against 9% for the median classic song. "Capitán Miranda"
  (2007) and "Soy tu cantor" (2013) are modern songs in the old style.
- **For DJs: songs that say the same thing.** The embeddings find the closest songs in meaning: for "Cambalache",
  "Bronca" (1961), "Qué vachaché" (1926) and "Al mundo le falta un tornillo" (1933); for "Sur", "Boedo y San Juan"
  (1943) and "Viejo Buenos Aires" (1964).

**Limits.** The modern songs are a small sample, chosen by Todo Tango, and a few writers dominate it. A song's year
is its first known year, often its first recording, so a song held back during the ban can count as a song of 1949
or later. Wiktionary misses common lunfardo words such as mina, pibe and gil, and a lyricist's gender is guessed from
the first name. The model reads meaning, not style, and its topics are groupings of a continuum: started from another
random point, k-means keeps about three songs in four in the same topic.

## Prior work

Two large computational studies of tango lyrics draw on the same scrape. Rosati (2022) fitted an LDA topic model to
5,617 Todo Tango lyrics, of which about a third had a date
([RELMIS](https://dialnet.unirioja.es/descarga/articulo/9513690.pdf)). Martínez-Gamboa (2026) measured metre,
polarity and lunfardo in 6,811 lyrics ([Contrapulso](https://contrapulso.uahurtado.cl/index.php/cp/article/download/332/144/1509));
that number and his period counts match El Recodo's recording pages, so his unit is the recording, not the song.
Neither study tests its changes against chance. This project counts songs, uses only dated ones, and checks each
change with resampling by lyricist or a permutation test. On whether tango kept getting sadder after 1950, where the
two studies disagree, it sides with Rosati: heartbreak peaks in the 1940s and falls after 1960.

## Files

- [analysis.ipynb](analysis.ipynb): the analysis, with its outputs
- [get_data.py](get_data.py): downloads the three sources and checks the two scrapes, standard library only
- [slides.pdf](slides.pdf): the presentation
- [figures/](figures): the charts

## Run it

```bash
pip install -r requirements.txt
python get_data.py                  # 14 MB into data/, about a minute
jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
```

The first run downloads the language model (2.2 GB) and reads every song, about four minutes on an Apple M4; the
embeddings are then kept in `data/embeddings.npz`. On other hardware the numbers can differ slightly.

Data: [El Recodo](https://www.el-recodo.com) and [Todo Tango](https://www.todotango.com), as scraped and shared by
[gefero](https://github.com/gefero/tango_scrap); lunfardo words from
[Wiktionary](https://es.wiktionary.org/wiki/Categor%C3%ADa:ES:Lunfardo), CC BY-SA 4.0. The lyrics belong to their
authors.

## Metis projects

Seven projects from the Metis Data Science and Machine Learning Bootcamp, 2022:

1. [MTA advertising](https://github.com/Krystkowiakk/Top-10-Stations-for-MTA-Advertising): exploratory data analysis
2. [IMDb TV ratings](https://github.com/Krystkowiakk/IMDB-TV-Rating-Predictor): regression
3. [Board game market](https://github.com/Krystkowiakk/Board-Games-Design-Accelerator): business analysis and dashboards
4. [Heart disease classification](https://github.com/Krystkowiakk/Heart-Disease-Patients-Classification): classification
5. **Tango lyrics NLP**: natural language processing
6. [Plastic or glass](https://github.com/Krystkowiakk/Plastic-or-Glass---Image-Classification-with-Deep-Learning): deep learning
7. [Heart disease web app](https://github.com/Krystkowiakk/Heart-Disease-Patients-Classification-with-a-Web-App): data engineering and a web app
