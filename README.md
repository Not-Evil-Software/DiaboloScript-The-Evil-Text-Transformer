DiaboloScript – The Evil Text Transformer

A tiny, open‑source command‑line tool that turns ordinary text into a dramatic, villain‑styled version.  Feed a sentence, a file, or a stream of logs and watch the output glow with menace.

## Features

- **Evil Lexicon Swapping** – Replace everyday words with overdramatic synonyms using a configurable dictionary.
- **Villainous Punctuation** – Adds dramatic exclamation marks and ominous emojis at sentence ends.
- **Colorized Output** – ANSI colors to make the text feel like a laboratory reactor.
- **Pipe‑Friendly** – Works seamlessly with Unix pipelines.
- **Batch File Support** – Process multiple files into a `diabolo_output/` folder.
- **Configurable Lexicon** – Edit `diabolo.cfg` to tweak the evilness.
- **Built‑in Demo Mode** – `diabolo --demo` prints a villain monologue.

## Installation

```bash
git clone https://github.com/EvilWare/DiaboloScript.git
cd DiaboloScript
make
sudo make install
```

## Usage

```bash
# Transform a single sentence
$ diabolo "Your ordinary text here."

# Pipe through cat
$ cat boring.txt | diabolo | less

# Batch process files
$ diabolo file1.txt file2.txt
```

Enjoy your newly diabolical prose!