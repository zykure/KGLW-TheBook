#!/usr/bin/env python

import sys, json
import matplotlib.pyplot as plt
from matplotlib import cm, colors

# Allowed characters to keep (any others are removed from words)
PRINTABLE_CHARS = \
    r"0123456789abcdefghijklmnopqrstuvwxyz-' "

# List of words to exclude (besides wordlists, see below)
EXCLUDED_WORDS = [
]

# Minimum length of words to consider (excl. apostrophes)
MIN_LENGTH = 5

# Maximum number of words to show
MAX_WORDS = 25

# Default colomap for plots
COLORMAP = "PuBuGn_r"

# If true, show plots while program is running
SHOW_PLOTS = True

##

def read_lyrics():
    with open('all_lyrics.json') as f:
        lyrics = json.loads(f.read())
    return lyrics

def read_wordlist(name: str):
    words = []
    with open(f'{name}.txt') as f:
        for line in f.readlines():
            words.append(line.strip())
    return words

def get_stats(lyrics, wordlist_incl=[], wordlist_excl=[]):
    stats = {}
    num_total = 0
    num_excluded = 0

    wordlist_incl = set(wordlist_incl)
    wordlist_excl = set(wordlist_excl)

    for album in lyrics['albums']:
        album_name = album['name']

        for song in album['songs']:
            song_name = song['name']

            for line in song['lyrics']:
                line = ''.join(filter(lambda x: x in PRINTABLE_CHARS, line.lower()))

                for word in line.split():
                    num_total += 1

                    if word in EXCLUDED_WORDS:
                        num_excluded += 1
                        continue
                    word_len = len(word) - word.count("'") # ignore apostrophes
                    if word_len < MIN_LENGTH:
                        num_excluded += 1
                        continue
                    if wordlist_incl and word not in wordlist_incl:
                        num_excluded += 1
                        continue
                    if wordlist_excl and word in wordlist_excl:
                        num_excluded += 1
                        continue

                    if word not in stats:
                        stats[word] = 1
                    else:
                        stats[word] += 1

    sorted_stats = list(sorted(stats.items(), key=lambda item: item[1], reverse=True))[:MAX_WORDS]

    print(f"rank word                 count")
    print(f"---- -------------------- -----")
    for i, (word, count) in enumerate(sorted_stats):
        print(f"{i+1:3d}. {word:20s} [{count:d}]")

    print()
    print(f"A total of {num_total} words was processed, {num_excluded} were excluded by filters.")
    print()

    return (sorted_stats, num_total, num_excluded)

def plot_stats(sorted_stats, num_total: int, num_excluded: int, title: str, cmap: str = ''):
    fig = plt.figure(figsize=(16,10))
    ax = plt.gca()

    num_words = len(sorted_stats)
    cmap = cm.get_cmap(cmap or COLORMAP)
    norm = colors.Normalize(vmin=0, vmax=num_words)

    words, counts = zip(*sorted_stats)
    bar_colors = [cmap(norm(i)) for i in range(num_words)]

    p = ax.bar(words, counts, color=bar_colors)
    ax.bar_label(p)
    ax.tick_params('x', rotation=45)
    #ax.set_yticks([])
    ax.set_ylabel('No. of occurrences')
    ax.set_title(f'{num_total} words total, {num_excluded} excluded from plot ({100*num_excluded/num_total:.0f}%)' + \
        f'. Filters: {title}.')
    plt.suptitle(f'Top-{num_words:d} of most used words in Gizz songs', fontsize=16)
    plt.tight_layout()

    filename = f"words-{title}.png"
    plt.savefig(filename, dpi=100)

    print(f"Plot saved to file: {filename}")
    print()

    if SHOW_PLOTS:
        plt.show()

##

lyrics = read_lyrics()

##

wordlist_incl = []
wordlist_excl = []

result = get_stats(lyrics, wordlist_incl, wordlist_excl)
plot_stats(*result, title="all", cmap="Spectral")

##

wordlist_incl = []
wordlist_excl = []

#wordlist_incl = read_wordlist('top_english_nouns_lower_20000')
wordlist_incl += read_wordlist('English-word-lists-parts-of-speech-approximate/nouns/mostly-nouns')
wordlist_incl += read_wordlist('English-word-lists-parts-of-speech-approximate/nouns/mostly-plural-nouns')

result = get_stats(lyrics, wordlist_incl, wordlist_excl)
plot_stats(*result, title="nouns", cmap="Blues_r")

##

wordlist_incl = []
wordlist_excl = []

#wordlist_incl = read_wordlist('top_english_verbs_lower_20000')
wordlist_incl += read_wordlist('English-word-lists-parts-of-speech-approximate/verbs/mostly-verbs-infinitive')
wordlist_incl += read_wordlist('English-word-lists-parts-of-speech-approximate/verbs/mostly-verbs-present-tense')
wordlist_incl += read_wordlist('English-word-lists-parts-of-speech-approximate/verbs/mostly-verbs-past-tense')

result = get_stats(lyrics, wordlist_incl, wordlist_excl)
plot_stats(*result, title="verbs", cmap="Reds_r")

##

wordlist_incl = []
wordlist_excl = []

#wordlist_excl += read_wordlist('top_english_conjs_lower_500') # conjunctions
#wordlist_excl += read_wordlist('top_english_dets_lower_500') # determiners/articles
#wordlist_excl += read_wordlist('top_english_prons_lower_10000') # pronouns
wordlist_excl += read_wordlist('English-word-lists-parts-of-speech-approximate/other-categories/mostly-conjunctions')
wordlist_excl += read_wordlist('English-word-lists-parts-of-speech-approximate/other-categories/mostly-prepositions')

result = get_stats(lyrics, wordlist_incl, wordlist_excl)
plot_stats(*result, title="custom", cmap="Greens_r")
