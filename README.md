<a href="https://lsma.co.uk/courses"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/lsma-walk-courses.svg" alt="LSMA, London School of Multiomics and AI: learn by doing, on real data" width="100%"></a>

# Independent project: Introduction to Python

LSMA · Introduction to Python · Independent project

<p>
<img src="https://img.shields.io/badge/LSMA-independent%20project-D9481F?style=flat-square" alt="LSMA independent project">
<img src="https://img.shields.io/badge/course-Introduction%20to%20Python-0F1B33?style=flat-square" alt="Course">
<img src="https://img.shields.io/badge/language-Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Language">
<img src="https://img.shields.io/badge/checks-automatic-2F7D5B?style=flat-square&logo=githubactions&logoColor=white" alt="Automatic checks">
</p>

## What this is

The independent project is the final lesson of the course. The four module projects gave you a question, the data and the checkpoints. Here you choose the question, find or build the data, decide on the methods and write it up yourself.

Completing it is part of finishing the course and earning the free LSMA certificate.

You will use everything from the four modules: clean, readable Python (Module 1), honest figures (Module 2), code you have tested and an open account of any AI help (Module 3), and a fair machine learning analysis (Module 4). Allow 8 to 15 hours, spread over a few weeks.

Use public or synthetic data only. Never use real patient records or any data that could identify a person.

## Choose a route

Read [ROUTES.md](ROUTES.md) for the details of each route.

| Route | In one line |
|---|---|
| **A · Guided start** | Take the Module 4 diabetes model further, with a question and steps we suggest. |
| **B · Curated dataset** | Pick one of five named, openly licensed public datasets and ask your own question of it. |
| **C · Your own question** | Bring your own question and your own public or synthetic data. |

If you are not sure, choose A. It is just as valid as B or C, and the rubric is the same for every route.

## What is in this repository

| File or folder | What it is for |
|---|---|
| `plan.md` | Your one-page plan. Fill it in **before** you start the analysis. |
| `data/README.md` | A record of every data source: name, link, licence, date accessed, processing. |
| `scripts/` | Your code. `analysis.py` is a starter with a TODO for each step; `get_data.py` is a starter for downloading data. You may also use a Jupyter notebook here. |
| `figures/` | Your figures (PNG, SVG, PDF or JPG). |
| `results/` | Tables and numbers your code writes. |
| `report.md` | Your written report, with the headings already in place. |
| `RUBRIC.md` | The rubric to review your own work against. |
| `CHECKLIST.md` | The last thing you tick before you share. |

## Steps

1. **Get your own copy.** Use the GitHub Classroom invitation link in the independent project lesson on [lsma.co.uk](https://lsma.co.uk), or press **Use this template** on this page. Clone it, or open it in GitHub Codespaces.
2. **Plan.** Choose a route and fill in `plan.md`: your question, why it matters, the data, the methods, the figures you expect and the risks. Push it.
3. **Data.** Get the data and record it in `data/README.md`. Small files (a few MB) can go in `data/`. Anything over 50 MB must not be committed: download it with `scripts/get_data.py` into `data/raw/`, which is ignored by git.
4. **Analysis.** Write your code in `scripts/`. Fix every random seed, keep a test set locked until the end, and save figures to `figures/` and tables to `results/`. Run everything from the top folder of your copy.
5. **Report.** Write `report.md`: 1,500 to 2,500 words, not counting the References. Show your figures in it, give your numbers next to a baseline, and state the limits. Under **Reproducibility**, give the one-line command that reruns your analysis from scratch. Under **AI use**, say which tools you used, for what, and how you checked the output, or say that you used none.
6. **Review.** Go through [RUBRIC.md](RUBRIC.md) honestly and improve the weakest part.
7. **Share.** Tick every box in `CHECKLIST.md`, then push.

Install the packages you need once, for example `pip install pandas matplotlib seaborn scikit-learn`. If you add others, list them in your report under Reproducibility (or in a `requirements.txt`).

## How the check works

Every push runs the **Checks** tab (GitHub Actions). You can run the same checks on your own computer at any time: `python tests/check_results.py`.

The check does not mark your science. It only confirms the project is complete enough to share. Each line starts with PASS or FAIL:

- `plan.md` has a route (A, B or C) and every heading filled in.
- `report.md` has all its headings filled in, 1,500 to 2,500 words (not counting References), an AI use section and at least 3 references or data citations.
- `figures/` holds at least 3 figures, each over 5 KB and each named in `report.md`.
- `scripts/` holds code you have written (not the untouched starter), and the report or README gives the one-line run command.
- `data/README.md` lists at least one source with a link and a licence, and no file over 50 MB is committed.
- No passwords, API keys or tokens, and no CSV columns that look like personal data (name, email, address, postcode, date of birth, NHS number, phone).
- Every box in `CHECKLIST.md` is ticked.

A green tick means the project is complete. The quality of the work is judged by you, with the rubric.

## If a check fails

Open the failed run in the Actions tab and read the log, for example `FAIL  Report · length: report.md has 1,210 words ...`. The message tells you what to look at. Fix it and push again. You can push as often as you like.

## How to share it

Keep your copy **private** while you work. When you have finished and the checks pass, you may make it public as a portfolio piece: on GitHub, go to **Settings**, then **General**, then **Danger Zone**, and change the visibility. Before you do, read your files once more for anything personal, and check that every dataset's licence allows you to share it. Add a link to the repository on your CV or LinkedIn profile, and say what question you asked in one sentence.

## Getting help

- The independent project lesson on lsma.co.uk, and the lessons named in [ROUTES.md](ROUTES.md).
- Helix, the course tutor.
- Email info@lsma.co.uk.

Never post personal data in public, in an issue, a commit or a file.

**Follow LSMA**

<p>
  <a href="https://lsma.co.uk"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/btn-lsma-website.svg" alt="LSMA: lsma.co.uk" height="54"></a>
  <a href="https://www.linkedin.com/showcase/113252126/"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/btn-lsma-linkedin.svg" alt="LSMA on LinkedIn" height="54"></a>
  <a href="https://www.instagram.com/lsma.uk/"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/btn-lsma-instagram.svg" alt="LSMA on Instagram: @lsma.uk" height="54"></a>
  <a href="mailto:info@lsma.co.uk"><img src="https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/btn-lsma-email.svg" alt="Email: info@lsma.co.uk" height="54"></a>
</p>

Good luck, and enjoy the project.

**Dr. Anas Alzaeem**<br>
Academic Director, LSMA

[![Dr. Anas Alzaeem, Academic Director, LSMA](https://raw.githubusercontent.com/MultiOmics-Intelligence/.github/main/assets/signature/LSMA_Banner_Anas_Alzaeem.png)](https://lsma.co.uk)

© 2026 MultiOmics Intelligence Ltd. LSMA is the education arm of MultiOmics Intelligence. Code licensed under MIT.
