<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/banner-dark.svg"><img alt="Document Analysis Tool: pick an English article and get its word list, a word cloud and an Excel report that marks which words are in your study list." src="docs/readme/banner-light.svg" width="100%"></picture>

<p align="center">
  <img alt="Python 3.12 tested" src="https://img.shields.io/badge/python-3.12%20tested-000066">
  <img alt="PySide6 desktop app" src="https://img.shields.io/badge/UI-PySide6-000066">
  <img alt="NLTK" src="https://img.shields.io/badge/NLP-NLTK%203.8.1-d39e00">
  <img alt="Output: Excel and PNG" src="https://img.shields.io/badge/output-.xlsx%20·%20.png-d39e00">
</p>

## 1 · What it is

**A small desktop app for English learners and teachers: choose an article, and it counts every word, shows the most common ones as a word cloud, and writes an Excel list that says which words are already in your study list.**

Before: you read an article and guess which words matter. After: you get every word reduced to its base form ("students" → "student", "challenging" → "challenge"), how often it appears, the forms it appeared in, and a Yes/No for "is it in my 3,000-word list?". Common words you choose to ignore are left out. An optional **AI Analysis** button asks GPT-2 to write on from the article's opening.

<img alt="The Document Analysis Tool window: a large word cloud with online, student, education and teacher, three file boxes for article, corpus and ignore list, and the AI Analysis, Open Report, Clear Fields and Start Analysis buttons" src="docs/readme/shot-main.png" width="100%">

<sub>The app on macOS after Start Analysis on the demo files (original screenshot, May 2024).</sub>

## 2 · Architecture

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/architecture-dark.svg"><img alt="Architecture: article, corpus and ignore files are chosen in view.py and MyController.py, which run ArticleAnalyzer.py (NLTK) and the optional AIAnalysis.py (GPT-2); they write a word cloud PNG and an Excel report." src="docs/readme/architecture-light.svg" width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/flow-dark.svg"><img alt="One analysis: pick files, press Start, tokenise and tag, lemmatise, count against the ignore list and corpus, show the word cloud and save the Excel report." src="docs/readme/flow-light.svg" width="100%"></picture>

## 3 · Screenshots

| The Excel report | The word cloud file |
|---|---|
| <img alt="Excel report sorted by frequency: online 37, learning 19, student 19, education 17, teacher 11, with word forms and a green Yes or red No for the corpus" src="docs/readme/shot-excel.png"> | <img alt="Word cloud saved as PNG, with education, student, online and teacher largest" src="docs/readme/shot-wordcloud.png"> |

<sub>Both made fresh for this README by running `ArticleAnalyzer.py` on the demo files in [`tests/`](tests/) (2026-12-05). The Excel sheet is shown as a table, sorted by frequency; the file itself is in the order words first appear.</sub>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/stats-dark.svg"><img alt="Demo run: 330 different words counted, 230 of them in the 3,000-word list, 2,997 words in the corpus file, 2.9 seconds. Most frequent: online 37, student 19, learning 19, education 17, teacher 11, opportunity 10." src="docs/readme/stats-light.svg" width="100%"></picture>

## 4 · Install

```bash
git clone https://github.com/GabrielPower1969/AI_ArticleAnalysis_Project.git
cd AI_ArticleAnalysis_Project
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install PySide6 "nltk==3.8.1" wordcloud matplotlib pandas openpyxl
python main.py
```

In the window, press **Clear Fields**, then choose `tests/demo_article.txt`, `tests/demo_words_3000.txt` and `tests/demo_words_ignore.txt` and press **Start Analysis**. Results go to `tests/result/`.

Try the analysis without the window:

<img alt="Terminal: python ArticleAnalyzer.py saves a word cloud PNG and an Excel report under tests/result" src="docs/readme/terminal.svg" width="100%">

| You need | Version | Why |
|---|---|---|
| Python | 3.12 tested | Runs everything |
| NLTK | **3.8.1** | Newer NLTK renamed the tagger and tokenizer data this code downloads |
| PySide6 | 6.x | The desktop window |
| wordcloud, matplotlib | any recent | The word cloud picture |
| pandas, openpyxl | any recent | The Excel report |
| transformers + torch (optional) | recent | Only for the **AI Analysis** button; downloads the GPT-2 model on first use |

<sub>Tested here: `ArticleAnalyzer.py` on the demo files with the packages above (Python 3.12, NLTK 3.8.1). The window and the AI button were not re-run for this README. On first run NLTK downloads its data (about 140 MB) into your NLTK data folder. `requirements.txt` is a full environment snapshot (TensorFlow, wxPython, Streamlit and more) and is not needed; the line above is enough for the word analysis.</sub>

## 5 · The architecture in plain words

Think of it as **a language teacher with a highlighter.** The teacher reads your article, turns every word back into its dictionary form, crosses out the boring ones, counts the rest, and marks the ones that are on your vocabulary list. Then they draw a poster of the most common words.

| Part | In plain words | Where in the code |
|---|---|---|
| The start button | Starts the app and paints it dark navy with a yellow "go" button | [`main.py`](main.py) |
| The window | Three file boxes (drag and drop works), four buttons, a big area for the picture | [`view.py`](view.py) |
| The switchboard | What happens when each button is pressed; remembers your last three files | [`MyController.py`](MyController.py) · [`Config.py`](Config.py) |
| The highlighter | Splits the text into words, tags each one, finds its base form, counts it, writes the Excel and the word cloud | [`ArticleAnalyzer.py`](ArticleAnalyzer.py) |
| The guest writer | Gives GPT-2 the first five sentences and lets it write on, in the background so the window stays alive | [`AIAnalysis.py`](AIAnalysis.py) |
| The diary | Logs what happened in each session | [`my_logger.py`](my_logger.py) · [`Logger.py`](Logger.py) |
| Practice material | A sample essay on post-pandemic education, a 3,000-word list and an ignore list | [`tests/`](tests/) |

**Follow one run:** you pick the demo essay and press **Start Analysis**. The **switchboard** hands the three paths to the **highlighter**. NLTK splits the essay into words and tags "students" as a plural noun, so the lemmatiser turns it into "student". "the" and "about" are on the ignore list and are skipped. "student" is on the 3,000-word list, so it gets a Yes. After the whole essay, 330 base words are left; the highlighter writes them to an Excel file, draws the word cloud from the ones in your list, and the **window** shows the picture.

**Why it is built this way:** the code is split into model (the analysis), view (the window) and controller (the buttons), so the analysis also runs on its own from a terminal, as above. Counting base forms instead of raw words means "learn", "learning" and "learned" are one entry, which is what a learner needs. The slow AI step runs in a separate thread so the window does not freeze.

<details><summary><b>Project layout</b></summary>

| Role | Files |
|---|---|
| Controller | `MyController.py` |
| Model | `AIAnalysis.py`, `ArticleAnalyzer.py`, `Config.py` |
| View | `view.py` |
| Logging | `Logger.py`, `my_logger.py` |
| Tests | `tests/test_ai_analysis.py`, `tests/test_article_analyzer.py` |
| Demo data | `tests/demo_article.txt`, `tests/demo_words_3000.txt`, `tests/demo_words_ignore.txt` |

</details>

<details><summary><b>Good to know</b></summary>

- `last_files.ini` remembers the last three files. The committed copy holds the author's own paths, so press **Clear Fields** on first start.
- **Open Report** uses the macOS `open` command.
- The analyzer calls `plt.show()`, so outside the app a plot window may pop up; set `MPLBACKEND=Agg` to skip it.
- Contributions are welcome: open an issue or a pull request.

</details>

---

<details><summary><b>中文速览</b></summary>

**一句话：** 一个给英语学习者用的桌面小工具：选一篇英文文章，它把每个词还原成原形并计数，画出词云，再生成 Excel，标出哪些词在你的 3000 词表里。另有一个可选的 GPT-2「AI Analysis」按钮。

**怎么装：** `pip install PySide6 "nltk==3.8.1" wordcloud matplotlib pandas openpyxl`，然后 `python main.py`；先点 Clear Fields，再选 `tests/` 里的三个示例文件，点黄色的 Start Analysis。只想看分析结果可以直接 `python ArticleAnalyzer.py`。

**架构一句话：** 像一位拿荧光笔的英语老师：`ArticleAnalyzer.py` 负责分词、词形还原、计数和标记词表；`view.py` 是窗口，`MyController.py` 管按钮，模型、界面、控制分开，所以分析部分也能单独在终端跑。

</details>

<sub>© 2024 Gabriel Chen · Christchurch, New Zealand</sub>
