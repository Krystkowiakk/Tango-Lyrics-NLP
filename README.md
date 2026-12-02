# Tango in its words, 1917–2016

![A cartoon tango orchestra with a singer in a red dress](cover.jpg)

**What do the songs we dance to say? A language model read 3,989 tango lyrics, and their story has five acts. To
1934, tango speaks lunfardo, the street slang of Buenos Aires, and sings of the cabaret and the arrabal. By 1935
lunfardo has faded, and heartbreak leads. In 1943–49 a
ban takes away vos, the everyday "you", while grey, rain and farewells arrive. After 1955, new tangos sing
of Buenos Aires, for listeners. And on the dance floor, tangos grieve, valses love, milongas sing the city, and one
orchestra records different songs with different singers.**

Metis project 5 of 7 · natural language processing · sentence embeddings (multilingual-e5-large-instruct), k-means,
cluster bootstrap, permutation tests and false-discovery-rate control · pandas, scikit-learn, matplotlib

## The goal

To tell the story of a century of tango lyrics, with numbers, for the people who dance and play these songs: what
the songs talk about, how that changed, and who sang what. Outside Argentina, most of us dance to these words
without understanding them.

The short version is in the [slides](slides.pdf); every number comes from the [notebook](analysis.ipynb).

## Six things to know

| | |
|---|---|
| Three rhythms | Tango has three: the tango itself, the **vals** (a tango waltz) and the **milonga** (older, lively, in two beats) |
| Golden age | About 1935–1955. Dance orchestras, named after their leaders, record with their own singers. Dancers name a record by both: Pugliese–Morán |
| Lunfardo | The street slang of Buenos Aires, born among immigrants and the poor: mina (woman), bacán (rich man), gil (fool) |
| Vos and tú | Two words for "you". **Vos** is everyday Buenos Aires speech. **Tú** is the "you" of school and poetry |
| Three places | The cabaret: a nightclub with a tango band. The arrabal: the poor outskirts of the city. A barrio: a neighbourhood |
| Three names | Gardel: tango's most famous singer, died 1935. D'Arienzo: the bandleader whose fast beat refilled the dance floors from 1935. Perón: Argentina's president, 1946–55 |

## The story in five acts

| Act | Years | |
|---|---|---|
| 1 | to 1934 | **The cabaret and the arrabal.** 1917: Gardel records the first tango that tells a story. Songs of nightclubs and poor outskirts, in lunfardo |
| 2 | 1935–1942 | **Lunfardo fades.** 1935: Gardel dies, and D'Arienzo's beat refills the dance floors. Lunfardo, fading since 1930, is rare, and radio now has rules against it. Heartbreak leads |
| 3 | 1943–1949 | **Censors and poets.** 1943: after a military coup, censors enforce those rules: the ban. Vos, the everyday "you", almost disappears. Grey, rain and farewells arrive. 1949: the ban is called off |
| 4 | after 1955 | **Buenos Aires, from the stage.** 1955: President Perón is overthrown, and the golden age ends as dancers leave tango for other music. New tangos are written for listening, and sing of the city |
| 5 | the records of 1935–59 | **On the dance floor.** Back to the records dancers still dance to: what each rhythm sings about, and what one orchestra recorded with each of its singers |

### What tango sings about

![16 topics in four families](figures/topics.png)

A third of all songs are about heartbreak. The language model sorts the songs into 16 topics, groups of songs about
similar things, in four families. Heartbreak and loss: 32 songs in every 100. Tango, the city and beyond: 31. Love
and tenderness: 18. Street life: 18. Beside each topic are two words its songs use more than other songs do; an
asterisk marks lunfardo.

![The four families of topics, year by year](figures/families-over-time.png)

Heartbreak led the golden age; later, the city. Songs about heartbreak are 32 in every 100 before 1935, 40 in
1935–42 and 16 after 1980. After 1980, one song in two is about tango, the city and beyond.

### Act 1 · To 1934: the cabaret and the arrabal

![Words that mark the songs up to 1934](figures/words-to-1934.png)

To 1934, tango speaks lunfardo. One song in three uses at least one lunfardo word (328 are counted), and one in
four is about street life: hard times, show-offs, the men and women of the cabaret.

Lunfardo belongs to the street. It was born in the late nineteenth century among the poor, the immigrants and the
underworld of Buenos Aires ([ASALE](https://www.asale.org/damer/lunfardo)); the cabaret, a luxury nightclub, is one
of the places the songs go to. Of the songs that use lunfardo, 44 in 100 name the arrabal, the barrio or their
characters, and 13 the cabaret or champagne.

The chart shows the words that most set these years apart. They tell one story, the girl from the arrabal kept by a
rich man in the world of the cabaret: bacán and bacana (the rich man and woman), percanta (woman, lover), cotorro (a
modest room), and the cabaret itself. Mano a mano (1923) uses three of these
words: percanta, bacán and bacana.

### Act 2 · 1935–1942: lunfardo fades

![Songs that use lunfardo, year by year, 1925–1955](figures/lunfardo-by-year.png)

By 1935, lunfardo has faded. One song in three uses it up to 1934, and one in ten in 1935–42; counted in words, it
falls from 6.3 in every 1,000 to 1.4. Of all three-year windows from 1928 to 1958, the largest drop starts in 1934.

Why did lunfardo fall before the ban? One reason: tango was reaching listeners beyond Buenos Aires, on radio and
in sound films, and lyricists wrote to be understood there. Alfredo Le Pera, who wrote Gardel's film songs, tried to
use "a language that would be understood by all the Spanish-speaking world"
([Todo Tango](https://www.todotango.com/english/artists/biography/1012/Alfredo-Le-Pera/)).

In 1933–35 radio also got rules against lunfardo: the radio regulation of 1933 (Decree 21.044) and its instructions to
broadcasters of August 1935 banned "modismos que bastardeen el idioma", idioms that corrupt the language
([Página/12](https://www.pagina12.com.ar/diario/suplementos/radar/9-4990-2008-12-14.html);
[Teseo](https://www.teseopress.com/tangoeinstituciones/chapter/el-tango-y-las-leyes-entre-el-olvido-y-la-reivindicacion/)).
They were rarely enforced: the ban came eight years later, in 1943. Lunfardo stays rare through the ban and comes
back after it, partly in older songs first recorded then.

Over the same years the cabaret and champagne fall from 8 songs in 100 to 2, and heartbreak rises from 32 to 40.
Heartbreak you may know: Toda mi vida (1941), Gricel (1942).

### Act 3 · 1943–1949: censors and poets

![Songs that say vos or tú, 1930–1960](figures/vos-by-year.png)

Under the ban, the everyday "you" almost disappears. After the coup of 4 June 1943, a military government
enforced radio's rules. First it banned lunfardo words, with lists of the "correct" words to use instead; soon a
language commission also banned vos
([Manus](https://www.todotango.com/english/history/chronicle/169/Cambalache-%C2%ABand-in-2000-too%C2%BB-Cambalache-and-the-censored-lyrics/)).
Songs that say vos fall from 23 in 100 (1938–42) to 8 (1943–45), and tú, the "you" of school and poetry, takes its
place. The low point is 1944: of 153 songs, 2 say vos and none uses lunfardo. The ban
ended on 25 March 1949, when President Perón called it off after meeting tango authors led by Homero Manzi
([Belmaña](https://www.todotango.com/english/history/chronicle/123/Los-mareados-Los-mareados/)). By 1950–52 vos is
back, in 26 songs in 100.

How sure is this? Of all three-year windows from 1928 to 1958, the two largest drops in vos start in 1944 and 1943,
and permutation tests put both the fall and the return beyond chance (p < 0.001). Lunfardo, already rare, falls from
1.6 to 0.4 words per 1,000 in 1943–45, and after the ban comes back to 4.2.

**One tango, before, during and after the ban.** Tanturi's orchestra recorded Bailongo de los domingos with Alberto
Castillo on 7 May 1943, a month before the coup. Bailongo is lunfardo for a dance, and the song says vos. On 13
July, Demare's orchestra recorded it with Raúl Berón as El baile de los domingos: the lunfardo word is gone from the
title and the text, and so is vos. On 9 May 1951 Demare recorded it again, under the first title.

![Grey, rain and farewells, before, during and after the ban](figures/poets.png)

In the years of the ban, grey, rain and farewells arrive. Songs that say grey: 3 in 100 in 1935–42, 11 in 1943–49, 4
in 1950–55. Rain, drizzle and fog: 3, 9 and 5. Farewell (adiós): 10, 16 and 8. As street words leave the songs, a
more literary vocabulary comes in: these are the years of the poets Homero Manzi, Enrique Cadícamo and Cátulo
Castillo. Songs you may know: Garúa ("Drizzle", 1943, Cadícamo), Fuimos ("We were", 1945, Manzi), María (1945,
Castillo).

### Act 4 · After 1955: Buenos Aires, from the stage

![The topics that changed after 1955](figures/classic-modern.png)

After 1955, new tangos sing of Buenos Aires, for listeners. In 1955 President Perón was overthrown, and dancers
left tango for other music. New tangos were written for the stage; when dancing came back in the 1980s, it was to
the old records.

Songs about Buenos Aires and its barrios go from 3 in 100 up to 1955 to 8 after; sky, sea and roads from 5 to 9;
songs about the tango itself from 5 to 9; sorrow and tears from 11 to 4. After 1980 the city is named in 9 songs in
100, against 2 before 1935, and escenario, the stage, is one of the words that mark the songs. The writers change
too: women wrote under 2 songs in 100 up to 1955, and 31 in 100 after 1980. A song you may know: Balada para un loco
("Ballad for a madman", 1969).

### Act 5 · On the dance floor

![What each rhythm sings about](figures/genres.png)

Tangos grieve, valses love, milongas sing the city. Dancers hear records, not songs, so this act counts the 3,384
tangos, valses and milongas that the orchestras recorded with a singer from 1935 to 1959: a song recorded ten times
counts ten times. Of every 100 tangos, 43 are about heartbreak. Of every 100 valses, 48 are love songs, and valses
say tú, the "you" of school and poetry (37 in 100, against 7 for vos). Of every 100 milongas, 85 are about the city:
53 about its tango and barrios, 32 about its street characters. Milongas almost never say tú (3 in 100).

![D'Arienzo with each of his five main singers](figures/darienzo.png)

Same orchestra, different singer, different songs. D'Arienzo had five singers with at least 25 tango recordings in
these years. With Echagüe, 52 tangos in every 100 are street songs, most of them recorded in 1944–57; among all
tango recordings of the same years, 14 are. With Bustos, 38. With Laborde, D'Arienzo recorded heartbreak: 58 in 100,
against 44. Mauré shows no clear leaning. The bandleader chose the songs for each voice, so the numbers show who
recorded what, not who chose. To hear: Echagüe in Cambalache, Laborde in Con alma de tango, Bustos in Muñeca brava.

![What each orchestra–singer pair sang about, against tango recordings of the same years](figures/pairs.png)

**All 29 pairs.** For every orchestra–singer pair with at least 25 tango recordings, the chart gives how many more
or fewer songs in 100 it has on each subject than tango recordings of the same years. A pair's years are split where
it stopped recording for three years or more. Each pair is compared with 2,000 random sets of recordings from the
same years. 14 pairs have a gap beyond chance, where chance alone would give about 4, and five gaps survive a
correction for all 116 comparisons (Benjamini–Hochberg, 5%), among them Pugliese with Morán on heartbreak (+35, as
in Sin palabras) and Canaro with Arenas on tango and the city (+23).

![How much lunfardo each pair's songs use, against the recordings of the same years](figures/lunfardo-by-pair.png)

D'Arienzo with Echagüe uses more than twice the lunfardo of the tango recordings of the same years (7.1 words per
1,000 against 3.0), and so does Tanturi with Castillo (4.8 against 2.1). Pugliese with Morán uses much less (0.9
against
3.9).

## Data and method

| | |
|---|---|
| Data | El Recodo, a tango discography: a scrape of 13,300 recording pages, with the orchestra, singer, lyricist, date and, for 6,811 of them, the lyrics. It gives each title one text, so it shows the repertoire the orchestras recorded. Todo Tango, a tango encyclopedia: 4,909 tangos, valses and milongas with lyrics, the lyricist and often the year; it adds most of the songs after 1955, as the encyclopedia chose them. Both shared on GitHub by gefero in 2019 |
| Songs | recordings with the same lyrics are one song; a Todo Tango song with the same title and genre and at least 30% of the same words is the same song. A song's year is its first known year: the earlier of its Todo Tango year and its first recording with a singer. Songs without a year are left out: 3,989 remain, 2,866 from El Recodo and 1,123 that only Todo Tango has |
| Periods | to 1934, 1935–42, 1943–49 (the ban), 1950–55, 1956–79 and 1980–2016. Act 5 counts recordings instead of songs: the 3,384 tangos, valses and milongas that the orchestras recorded with a singer from 1935 to 1959, linked to their songs |
| One way of writing | Todo Tango writes lyrics in lower case and without accents, El Recodo doesn't, and most songs after 1955, and nearly all after 1980, come from Todo Tango alone. So every song is put in one form (lower case, no accents or punctuation, a verse per line) before the model reads it, so that it can't tell newer songs by their spelling. Labels such as "estribillo" (chorus) and notes about prizes are removed |
| Embeddings | multilingual-e5-large-instruct, an open model that reads Spanish, with the instruction "Identify the main theme of these tango song lyrics": 1,024 numbers per song, close for songs with close meanings |
| Topics | PCA to 50 dimensions, then k-means, which puts each song in the group with the nearest centre. The number of topics is chosen by stability: from 14 to 30, the grouping is repeated from five other random starts and on ten samples of 80% of the songs, and 16 topics agree best with themselves (adjusted Rand index 0.59). Each topic is named from its typical songs and its distinctive words, by the weighted log-odds ratio of Monroe, Colaresi and Quinn (2008); topics are grouped into four families by the closeness of their centres |
| Ways of speaking | lunfardo: the words the Spanish Wiktionary marks as lunfardo, without 9 that are also everyday Spanish and with 18 common ones it lacks added by hand, 328 in all, counted per 1,000 words. Vos or tú: whether a song uses vos (vos, sos, tenés…) or tú (ti, contigo, eres, tienes…) |
| Uncertainty | songs by one lyricist aren't independent, and a few writers dominate the songs after 1955, so intervals resample lyricists (a cluster bootstrap). The ban is checked with permutation tests and a placebo test over every three-year window from 1928 to 1958. Orchestra–singer pairs are compared with 2,000 random sets of tango recordings from the same years; the notebook counts how many pairs would stand out by chance and applies the Benjamini–Hochberg correction for the number of comparisons |
| Lyrics | copyrighted, so they are not in this repository; the notebook shows only statistics, single words and song titles |

## Also in the notebook

- **Words that mark each period**, with how often and in how many songs.
- **Where lunfardo lives:** street-life songs use 10 lunfardo words per 1,000, love songs under 1; and songs that
  name the arrabal use more of it than songs that name the cabaret.
- **Buenos Aires in the lyrics:** the barrios and streets the songs name, Palermo, Corrientes, Pompeya and Barracas
  most often.
- **Lyricists:** a tree of the 31 lyricists with at least 25 dated songs, by what they write about. The street
  writers (Celedonio Flores, Manuel Romero, Enrique Dizeo, Enrique Santos Discépolo) form one group, the romantic
  writers (José María Contursi, Carlos Bahr, Luis Rubistein) another, and the writers of barrio and nostalgia (Homero
  Manzi, Cátulo Castillo, Enrique Cadícamo) a third, with the writers after 1955 (Horacio Ferrer, Marta Pizzo).
- **Songs ahead of their time:** a model trained on the other songs tells songs from before and after 1955 apart by
  meaning alone: in 80 of 100 pairs of one older and one newer song, the newer one scores higher (AUC 0.80). It
  gives "A media luz" (1924) an 82% chance of being a newer song, "Paciencia" (1937) 69% and "Cambalache" (1934) 57%,
  against 15% for the median song up to 1955.
- **Songs close in meaning:** for "Cambalache", "Bronca" (1961) and "Qué vachaché" (1926); for "Sur", "Boedo y San
  Juan" (1943) and "Viejo Buenos Aires" (1964). They talk about the same thing; they are not tanda suggestions.

## Limits

- **Words as published, not as sung.** El Recodo gives each title one text, the full published lyric, so a line
  changed for the censors is invisible unless the title changed too, and before about 1940 singers often sang only
  the refrain.
- **Years are first known years.** Often the first recording, so a song held back during the ban can look younger
  than it is.
- **The newest songs are a small, chosen sample.** After 1980 nearly all come from Todo Tango, and a few writers
  dominate them; the intervals resample whole lyricists for that reason.
- **Who recorded, not who chose.** The numbers show what each singer recorded. The bandleader picked the songs.
- **Imperfect lists and topics.** No lunfardo list is complete, and a lyricist's gender is guessed from the first
  name. The model reads meaning, not style, and its topics are one reasonable sorting, not the only one: started
  from another random point, k-means keeps about three songs in four in the same topic.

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
