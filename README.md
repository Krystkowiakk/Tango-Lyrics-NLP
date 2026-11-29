# Tango lyrics NLP

![A cartoon tango orchestra with a singer in a red dress](cover.jpg)

**What do tango lyrics talk about, and how did that change? Eleven themes run through 3,193 tangos, valses and
milongas from 1905 to 1959, from heartbreak and the old barrio to men, women and money. Lunfardo, the slang of
Buenos Aires, is a way of speaking rather than a theme: it is most common in songs about men, women and money, it
faded by the 1940s and partly came back in the 1950s, and a few singers, such as Julio Sosa and Echagüe, used far
more of it.**

Metis project 5 of 7 · natural language processing · pandas, scikit-learn, NLTK, matplotlib

## The question

Tango lyrics are known for heartbreak, the barrio and Buenos Aires slang. What do they really talk about, and in
what proportions? How did that change from the first recordings to the 1950s? Where does lunfardo appear?
Did the orchestras and singers whose recordings are still played at milongas sing about different things? And which
words mark each era and each lyricist?

## Data and method

| | |
|---|---|
| Data | El Recodo, a tango discography: a scrape of 13,300 recording pages, with the orchestra, singer, lyricist and date of each recording and the lyrics of 6,811. Todo Tango, a tango encyclopedia: 4,909 tangos, valses and milongas with lyrics, the lyricist and often the year. Both shared on GitHub by gefero in 2019 |
| Songs | recordings with the same lyrics are one song. A Todo Tango song with the same title and genre and at least 30% of the same words is the same song. 3,193 songs up to 1959: 2,669 from El Recodo and 524 that only Todo Tango has |
| Dates | the earliest of the Todo Tango year and the first recording with a singer |
| Lunfardo | the words the Spanish Wiktionary marks as lunfardo (319, those whose first sense is the lunfardo one), with the head word of each definition, such as dinero for vento (136 of them) |
| Words | lower case, accents ignored, without function words and the forms of the commonest verbs, and cut to stems by NLTK's Snowball stemmer; words in at least 8 songs and at most 40% of them, weighted by TF-IDF. For the themes, a lunfardo word with a Wiktionary meaning counts under it, so it joins the theme of what it means |
| Themes | non-negative matrix factorization (NMF). Eleven themes: the most stable number from six up, across ten random starts. Each theme is checked again in 44 other settings of the number of themes and the vocabulary |
| Orchestras and singers | 3,652 recordings with a singer from 1935 to 1959, each with its song's mix of themes and its lunfardo. Gaps from the average count only when random sets of recordings of the same size reach them less than 5 times in 100 |
| Marking words | weighted log-odds ratios with an informative Dirichlet prior (Monroe, Colaresi and Quinn, 2008), for each period and for each lyricist with at least 30 songs, with words as written |
| Lyrics | copyrighted, so they are not in this repository; the notebook shows only statistics, single words and song titles |

## Results

![Eleven themes: their share of all lyrics, and their top words](figures/themes.png)

- **Eleven themes.** The largest are men, women and money (13.9% of all lyrics) and heartbreak (12.5%). Then come
  pleading for love, dreams and romance, night and sky, the old barrio, kisses, farewell and absence, song and
  guitar, the tango and its bandoneón, and the dance. Ten of them come back, with 5 of their 10 top words, in at
  least 91% of the other settings; night and sky comes back in 55%.
- **Lunfardo gathers in a few themes.** Songs about men, women and money use 6.5 lunfardo words per 1,000, three
  times the average, and still the most, 5.7, in a model fitted without any lunfardo word. The dance, the barrio and
  the tango itself come next; farewells, kisses and the night sky use the least.
- **Lunfardo faded and partly came back:** 4.6 words per 1,000 up to 1929, 0.6 in the 1940s and 1.6 in the 1950s.
  29% of the songs up to 1929 use at least one Wiktionary lunfardo word, and 5% in the 1940s. Songs about men,
  women and money follow the same curve: 20% of the lyrics up to 1929, 8% in the 1940s and 15% in the 1950s.
- **The 1940s turned to farewells.** Farewells grow from 3% of the lyrics before 1930 to 12% in the 1940s, and the
  words of the decade are tango, voice, farewell, grey, shadow and hope. The 1950s turn to pleading for love, at
  15%, and to drink: alcohol, curda, copa.
- **Each genre has its themes.** Dreams and romance make up 22% of the lyrics of valses and 4% of those of
  milongas. Milongas sing of the dance (20%), of men, women and money (19%) and of the barrio (13%).
- **A few singers stand out more than any orchestra.** Echagüe, Julio Sosa and Mario Bustos sang 15 to 19 points
  more about men, women and money than the average; Raúl Iriarte and Oscar Serpa 12 to 14 points more farewells.
  Julio Sosa's songs use 5.7 lunfardo words per 1,000 and Echagüe's 3.9, against 1.5 for all recordings from 1935
  to 1959. Among orchestras, Caló's and Fresedo's singers sang 7 points more farewells.
- **Each lyricist has his own words:** Manzi's murmurs, clouds and the south, Cátulo Castillo's mist and grey,
  Celedonio Flores's lunfardo, and Discépolo's horror and death.

![Lunfardo words per 1,000 words, by theme](figures/lunfardo-by-theme.png)

![How each singer's songs differ from the average](figures/singers.png)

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

Data: [El Recodo](https://www.el-recodo.com) and [Todo Tango](https://www.todotango.com), as scraped and shared by
[gefero](https://github.com/gefero/tango_scrap); lunfardo words and their meanings from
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
