# Tango in its words, 1917–2016

![A cartoon tango orchestra with a singer in a red dress](cover.jpg)

**What do the songs we dance to say? A multilingual language model reads 3,989 dated tango songs, and set beside
tango's history, the numbers tell a century in five acts. To 1934, tango sang of the cabaret and the street, in
slang. From 1935, slang faded, in the years of radio's rules against it, and heartbreak led. Under the censors
of 1943–1949, vos, the Buenos Aires "you", fell by two-thirds, and the poets brought grey, rain and farewells. After
1955, tango sang of Buenos Aires, from the stage, while dancers kept the golden-age records. And on the dance floor,
tangos grieve, valses love and milongas walk the street, and each of D'Arienzo's singers had his own kind of song.**

Metis project 5 of 7 · natural language processing · sentence embeddings (multilingual-e5-large-instruct), k-means,
cluster bootstrap, permutation tests and false-discovery-rate control · pandas, scikit-learn, matplotlib

## The goal

To tell, with numbers, the story of a century of tango lyrics for the people who dance and play these songs: what
the songs talk about, how that changed, and who sang what. Many dancers outside Argentina dance to these words
without understanding them.

The story has five acts:

1. **To 1934: the cabaret and the arrabal, in slang.** Tango sings of the cabaret, the poor outskirts and their
   characters, in lunfardo, the slang of Buenos Aires.
2. **1935–1942: slang fades.** Lunfardo, falling since about 1930, hits bottom in the years of radio's rules against
   slang (1933–35) and of D'Arienzo bringing the dancers back, and heartbreak leads.
3. **1943–1949: censors and poets.** The military government enforces the radio rules: vos falls by two-thirds, and
   grey, rain, shadow and farewells jump.
4. **After 1955: Buenos Aires, from the stage.** Tango sings more of its city and of itself, in songs mostly heard in
   concerts, while dancers keep dancing to the golden-age records.
5. **On the dance floor.** The three rhythms sing of different things, and in D'Arienzo's orchestra each singer had
   his own kind of song.

On the time charts, numbered bands mark acts 1 to 4, and act 3's band is hatched: the years of the censorship;
1950–55, between acts 3 and 4, is the end of the golden age. Act 5 is not a period but a look at the recordings
dancers hear.

## Tango in brief

- **Tango** is the music and dance of Buenos Aires (Argentina) and Montevideo (Uruguay), which took shape in the
  1880s and 1890s. Its first songs were light verses; from 1917, when Carlos Gardel sang Mi noche triste, a tango
  song tells a story, usually in the first person, usually by a man.
- It has three rhythms: the **tango** itself; the **vals**, a tango waltz in three beats; and the **milonga**, an
  older, lively rhythm in two beats and one of tango's roots. A milonga is also a social dance evening.
- In the **golden age**, about 1935 to 1955, dance orchestras known by their leader's name (D'Arienzo, Troilo, Di
  Sarli and others) recorded with their own singers. DJs still play these recordings in **tandas**: three or four
  recordings of one rhythm by one orchestra, from a few years, with one singer or none, between short non-tango
  pieces called cortinas. Dancers name a recording by its orchestra and singer: Pugliese–Morán, D'Arienzo–Echagüe.
- **Lunfardo** is the slang of Buenos Aires, born among immigrants and the urban poor, with many words from Italian:
  mina (woman), laburo (work), bacán (rich man), gil (fool).
- **Vos** is how Buenos Aires says "you" in everyday speech (vos sos, "you are"); **tú** (tú eres) was the polished
  form of school, formal writing and poetry.
- Other words that recur: **barrio** (neighbourhood), **arrabal** (the poor outskirts), **porteño** (from Buenos
  Aires, the port city), **bandoneón** (the button accordion of tango).

The turning points: 1917, the first tango that tells a story; 1933–35, radio's rules against slang; 1935, the death
of Carlos Gardel, tango's most famous singer, and Juan D'Arienzo's beat bringing the dancers back; June 1943, a military coup,
after which the government enforced those rules; 25 March 1949, when President Juan Perón lifted the ban by his word;
1955, the fall of Perón and the start of tango's eclipse, as dancers turned to other music, until the dance came back
from the mid-1980s. The charts give every Spanish word they show an English meaning, and mark lunfardo words with an
asterisk.

## Data and method

| | |
|---|---|
| Data | El Recodo, a tango discography: a scrape of 13,300 recording pages, with the orchestra, singer, lyricist, date and, for 6,811 of them, the lyrics. It gives each title one text, so it shows the repertoire the orchestras recorded. Todo Tango, a tango encyclopedia: 4,909 tangos, valses and milongas with lyrics, the lyricist and often the year; it adds most of the songs after 1955, as the encyclopedia chose them. Both shared on GitHub by gefero in 2019 |
| Songs | recordings with the same lyrics are one song; a Todo Tango song with the same title and genre and at least 30% of the same words is the same song. A song's year is its first known year: the earlier of its Todo Tango year and its first recording with a singer. Songs without a year are left out: 3,989 remain, 2,866 from El Recodo and 1,123 that only Todo Tango has |
| Acts | the periods follow the history: to 1934, 1935–42, 1943–49 (the censorship), 1950–55, 1956–79 and 1980–2016. Classic means up to 1955, modern from 1956 on. Act 5 counts recordings instead of songs: the 3,384 tangos, valses and milongas that the orchestras recorded with a singer from 1935 to 1959, linked to their songs |
| One way of writing | Todo Tango writes lyrics in lower case and without accents, El Recodo doesn't, and nearly all modern songs come from Todo Tango. So every song is put in one form (lower case, no accents or punctuation, a verse per line) before the model reads it, so that it can't tell modern songs by their spelling. Labels such as "estribillo" (chorus) and notes about prizes are removed |
| Embeddings | multilingual-e5-large-instruct, an open model that reads Spanish, with the instruction "Identify the main theme of these tango song lyrics": 1,024 numbers per song, close for songs with close meanings |
| Topics | PCA to 50 dimensions, then k-means, which puts each song in the group with the nearest centre. The number of topics is chosen by stability: from 14 to 30, the grouping is repeated from five other random starts and on ten samples of 80% of the songs, and 16 topics agree best with themselves (adjusted Rand index 0.59). Each topic is named from its typical songs and its distinctive words, by the weighted log-odds ratio of Monroe, Colaresi and Quinn (2008); topics are grouped into four families by the closeness of their centres |
| Ways of speaking | lunfardo: the words the Spanish Wiktionary marks as lunfardo, without 9 that are also everyday Spanish and with 18 common ones it lacks added by hand, 328 in all, counted per 1,000 words. Vos or tú: whether a song uses vos (vos, sos, tenés…) or tú (ti, contigo, eres, tienes…) |
| Uncertainty | songs by one lyricist aren't independent, and a few writers dominate the modern songs, so intervals resample lyricists (a cluster bootstrap). The censorship is checked with permutation tests and a placebo test over every three-year window from 1928 to 1958. Orchestra–singer pairs are compared with 2,000 random sets of tango recordings from the same years; the notebook counts how many pairs would stand out by chance and applies the Benjamini–Hochberg correction for the number of comparisons |
| Lyrics | copyrighted, so they are not in this repository; the notebook shows only statistics, single words and song titles |

## The story

![16 topics in four families, and their distinctive words](figures/topics.png)

**What tango sings about.** Heartbreak and loss make up 32% of the songs, tango, the city and beyond 31%, love and
tenderness 18% and street life 18%. The largest single topics are hurt and forgiveness, sorrow and tears, and lost
love, with about 9% of the songs each.

![The four families of topics, year by year, with the acts](figures/families-over-time.png)

**A century in one chart.** Heartbreak and loss rise from 32% of the songs before 1935 to 38–40% in 1935–49, then
fall to 16% after 1980. Street life sinks during the censorship. Tango, the city and beyond reaches half of the songs
after 1980.

### Act 1 · To 1934: the cabaret and the arrabal, in slang

![The words that mark the songs up to 1934](figures/cabaret-words.png)

A quarter of the songs are about street life. A third use lunfardo, and 6.3 words in every 1,000 are slang. The words
that mark these years are the cabaret's: cotorro (love nest), bacán and bacana (the rich man and woman), percanta
(woman), cabaret itself. The cabaret and champagne are in 8% of these songs, and the mother in 14%. Well-known
street-life songs of these years: La maleva (1922), Yira yira (1930).

### Act 2 · 1935–1942: slang fades

![Lunfardo, the cabaret and heartbreak, period by period](figures/slang-fades.png)

Lunfardo, falling since about 1930, hits bottom in 1935–36: of all three-year windows from 1928 to 1958, the
largest drop starts in 1934, and the songs of 1935–42 use 1.4 slang words per 1,000, against 6.3 in those up to 1934.
These are the years of radio's rules against slang: the radio regulation of 1933 (Decree 21.044) and its instructions to broadcasters of August 1935 banned "modismos que
bastardeen el idioma", idioms that corrupt the language, though they were enforced only now and then until 1943
([Página/12](https://www.pagina12.com.ar/diario/suplementos/radar/9-4990-2008-12-14.html);
[Teseo](https://www.teseopress.com/tangoeinstituciones/chapter/el-tango-y-las-leyes-entre-el-olvido-y-la-reivindicacion/)).
They are also the years of Gardel's death and of D'Arienzo's beat bringing the dancers back. The cabaret and
champagne fall from 8% of the songs to 2%, and heartbreak and loss rise from 32% of the songs to 40%, and stay at
33–40% until 1955. Well-known songs: Los mareados (1942), Toda mi vida (1941).

### Act 3 · 1943–1949: censors and poets

![Lunfardo, vos and tú in new songs, year by year, with the censorship of 1943–1949](figures/censorship.png)

After the coup of 4 June 1943, the government enforced the radio rules: a resolution on 10 June, and on 18 June a
list of lunfardo words with the "correct" words to use instead. A language commission under the minister of
education, Gustavo Martínez Zuviría, chaired by Monsignor Gustavo Franceschi, also banned voseo, saying vos
([Manus](https://www.todotango.com/english/history/chronicle/169/Cambalache-%C2%ABand-in-2000-too%C2%BB-Cambalache-and-the-censored-lyrics/)).
On 25 March 1949, after tango authors led by Homero Manzi met him, President Perón lifted the ban by his word,
without a law or decree
([Belmaña](https://www.todotango.com/english/history/chronicle/123/Los-mareados-Los-mareados/)); the broadcasting
law of 1953 no longer banned popular speech.

Vos is in 23% of the songs of 1938–42 and in 8% of those of 1943–45, while tú rises from 13% to 23% of the songs of
1946–48. Vos starts to come back from 1946, and in 1950–52 it is in 26% of the songs and tú in 14%. Of all three-year
windows from 1928 to 1958, the two largest drops in vos start in 1944 and 1943, and permutation tests put both the
fall and the return beyond chance (p < 0.001). Lunfardo, already rare, falls from 1.6 to 0.4 words per 1,000, is
back to 1.4 by 1946–48, and after the ban comes back stronger, at 4.2 in 1950–52.

One song shows it. Tanturi and Castillo recorded Bailongo de los domingos on 7 May 1943, a month before the coup. On
13 July, Demare and Berón recorded it as El baile de los domingos, without the slang word bailongo and without vos.
In 1951 Demare recorded it again, with Alvarado, under its first title and with its first words.

![Grey, rain, shadow and farewell, period by period](figures/poets.png)

The same years are the poets' years. In 1943–49, grey is in 11% of the songs, against 3% in 1935–42, and rain,
drizzle and fog in 9%, against 3%; shadow rises from 15% to 19%, and farewell (adiós) from 10% to 16%. All of them
fall back in 1950–55. These are the years of Homero Manzi, Enrique Cadícamo and Cátulo Castillo, and some of the mood
may be authors writing around the censors. Well-known songs: Garúa (1943, Cadícamo), Después (1944, Manzi), Fuimos
(1945, Manzi), María (1945, Castillo).

### Act 4 · After 1955: Buenos Aires, from the stage

![The topics that changed after 1955](figures/classic-modern.png)

From 1956 on, songs about Buenos Aires and its barrios grow from 3% to 8% of the songs, about sky, sea and roads from
5% to 9%, about the tango from 5% to 9%, and about hard times and street wisdom from 4% to 7%, while sorrow and tears
fall from 11% to 4%, and the cabaret's characters fade. From 1980, the family tango, the city and beyond reaches half
of the songs, the city itself is named in 9% of them (2% before 1935), and escenario, the stage, marks them. The word
tango was rising already in the 1940s: from 12% of the songs before 1943 to 19% in 1943–49 and 22% from 1980.

These songs are mostly heard in concerts: when the dance came back from the mid-1980s, dancers danced to the
golden-age records. The writers change too: women wrote under 2% of the songs up to 1955 and 31% of those from 1980
on, and Marta Pizzo alone wrote 63. Well-known songs: La calesita (1956), Balada para un loco (1969, Horacio Ferrer
and Astor Piazzolla).

### Act 5 · On the dance floor

![What each rhythm sings about, in the recordings of 1935–1959](figures/genres.png)

**Three rhythms.** Dancers hear recordings, not songs, so this act counts the 3,384 tangos, valses and milongas that
the orchestras recorded with a singer from 1935 to 1959: a song recorded ten times counts ten times. Tangos carry the heartbreak, 43% of
them. Valses are love songs (48%) and say tú, the poetic "you" (37% of them, against 7% for vos). Milongas sing of the
dance, the city and the street (85% together); they say vos about as often as tangos (19% and 24%) but almost never
tú (3%, against 16%).

![What D'Arienzo recorded with each of his five main singers](figures/darienzo.png)

**One orchestra, five voices.** Dancers and DJs name a recording by its orchestra and singer, so the unit here is the
pair, in its tango recordings, compared with 2,000 random sets of tango recordings from the same years. The data show
who recorded what, not who chose: the orchestra leader picked the repertoire, often to suit each singer. The cleanest
comparison is one orchestra with several singers, and D'Arienzo had five singers with 25 or more tango recordings.
With Echagüe, D'Arienzo recorded 38 more street songs in 100 than the tango recordings of the same years, such as
Cambalache and Leguisamo solo, and 18 fewer about heartbreak; with Laborde, 14 more about heartbreak, such as Con alma
de tango and El vino triste. In 1957–59
Bustos sang the street (+25), as in Muñeca brava, and Valdez less of it (−11).

![What each orchestra–singer pair sang about, against tango recordings of the same years](figures/pairs.png)

**All the pairs.** Of the 29 orchestra–singer pairs with at least 25 tango recordings, 14 have a gap beyond chance,
where chance alone would give about 4; 23 of the 116 gaps are beyond chance, where chance alone would give about 6.
Five survive a correction for all 116 comparisons (Benjamini–Hochberg, at a 5% false discovery rate): D'Arienzo with
Echagüe on street life and on heartbreak, Pugliese with Morán on heartbreak (+35, as in Sin palabras), Canaro with
Arenas on tango and the city (+23), and D'Arienzo with Bustos on street life. A pair's years are split where it
stopped recording for three years or more, as Echagüe did with D'Arienzo from 1940 to 1943.

![How much lunfardo each pair's songs use, against the recordings of the same years](figures/lunfardo-by-pair.png)

D'Arienzo with Echagüe uses more than twice the lunfardo of the tango recordings of the same years (7.1 words per
1,000 against 3.0), and so does Tanturi with Castillo (4.8 against 2.1); De Angelis with Larroca is also high. Pugliese
with Morán (0.9 against 3.9), Fresedo with Pacheco, D'Arienzo with Valdez and Di Sarli with Serpa use clearly less.
Seven of the 29 pairs are outside the chance range, where chance alone would give one or two.

## Also in the notebook

- **Words that mark each period**, with how often and in how many songs.
- **Where lunfardo lives:** street-life songs use 10 lunfardo words per 1,000, love songs under 1.
- **Buenos Aires in the lyrics:** the barrios and streets the songs name, Palermo, Corrientes, Pompeya and Barracas
  most often.
- **Lyricists:** a tree of the 31 lyricists with at least 25 dated songs, by what they write about. The street
  writers (Celedonio Flores, Manuel Romero, Enrique Dizeo, Enrique Santos Discépolo) form one group, the romantic
  writers (José María Contursi, Carlos Bahr, Luis Rubistein) another, and the writers of barrio and nostalgia (Homero
  Manzi, Cátulo Castillo, Enrique Cadícamo) a third, with the modern writers (Horacio Ferrer, Marta Pizzo).
- **Songs ahead of their time:** a model trained on the other songs tells modern from classic songs by meaning alone:
  in 80 of 100 pairs of one classic and one modern song, the modern one scores higher (AUC 0.80). It gives "A media
  luz" (1924) an 82% chance of being modern, "Paciencia" (1937) 69% and "Cambalache" (1934) 57%, against 15% for the
  median classic song.
- **Songs close in meaning:** for "Cambalache", "Bronca" (1961) and "Qué vachaché" (1926); for "Sur", "Boedo y San
  Juan" (1943) and "Viejo Buenos Aires" (1964). They talk about the same thing; they are not tanda suggestions.

## Limits

- **Repertoire, not every word sung.** El Recodo gives each title one text, the full published lyric, so the words
  censors changed in some recordings are invisible unless the title changed too, and before about 1940 singers often
  sang only the refrain. The data show who recorded what, not who chose the songs.
- **First known years.** A song's year is often its first recording, so a song held back during the ban can count as
  a song of 1949 or later.
- **A chosen sample.** The songs after 1955 are Todo Tango's choice, and a few writers dominate them; the intervals
  resample whole lyricists for that reason.
- **Imperfect lists and topics.** No lunfardo list is complete, and a lyricist's gender is guessed from the first
  name. The model reads meaning, not style, and its topics are groupings of a continuum: started from another random
  point, k-means keeps about three songs in four in the same topic.

## Prior work

Two large computational studies of tango lyrics draw on the same scrape. Rosati (2022) fitted an LDA topic model to
5,617 Todo Tango lyrics, of which about a third had a date
([RELMIS](https://dialnet.unirioja.es/descarga/articulo/9513690.pdf)). Martínez-Gamboa (2026) measured metre,
polarity and lunfardo in 6,811 lyrics ([Contrapulso](https://contrapulso.uahurtado.cl/index.php/cp/article/download/332/144/1509));
that number and his period counts match El Recodo's recording pages, so his unit is the recording, not the song.
Neither study tests its changes against chance. This project counts songs, uses only dated ones, and checks each
change with resampling by lyricist or a permutation test. On whether tango kept getting sadder after 1950, where the
two studies disagree, it sides with Rosati: heartbreak peaks in 1935–1949 and falls after 1955.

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
