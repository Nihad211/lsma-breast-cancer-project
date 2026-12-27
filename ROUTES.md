# The three routes

Every route leads to the same things: a plan, a documented dataset, code that reruns from scratch, at least three honest figures and a report of 1,500 to 2,500 words. The rubric is the same for all three. Choose the route that gives you a question you care about and can answer in 8 to 15 hours.

Lesson numbers below are the course lesson numbers on lsma.co.uk.

---

## Route A · Guided start: take the diabetes model further

This route builds directly on the Module 4 project, *Predicting disease progression* (lesson 35). You already have the data, a cleaned workflow and a set of checked numbers. Now you ask a question a clinician might ask.

**Question.** Can baseline measurements flag the patients whose disease will progress most in the next year, and how much is lost if we use only three measurements instead of ten?

**Data.** The same 442 patients: `load_diabetes(as_frame=True, scaled=False)` from scikit-learn, or `data/diabetes.csv` from your Module 4 copy. Source: Efron et al. (2004); distributed with scikit-learn under the BSD-3-Clause licence. Record it in `data/README.md`.

**Suggested steps**

1. **Turn the number into a decision.** Split first (20% test, `random_state=42`). Then call a patient "high progression" if their target is in the top quarter of the **training** set. Compute that cut-off on the training set only and apply it to both sets. (Lesson 30, *Cross-validation and data leakage*.)
2. **Baseline.** What does a model that always predicts "not high" score? Report accuracy and why it is misleading here. (Lesson 29, *Evaluating a classifier*.)
3. **Full model against small model.** Logistic regression on all ten features, and on `bmi`, `s5` and `bp` only. Add one tree model (a random forest). Compare them with 5-fold `StratifiedKFold(shuffle=True, random_state=1)` on the training set, scored by ROC AUC. (Lessons 28, 30 and 31.)
4. **Test once.** Choose one model, write down why, then score it once on the test set: AUC, sensitivity and specificity at a threshold you justify, and a confusion matrix. (Lesson 29.)
5. **Can the risks be trusted?** A calibration table or curve and the Brier score. (Lesson 34, *Tuning, interpreting and reporting*.)
6. **Interpret.** Permutation importance on the test set, read with the warning about correlated features (s1 and s2). (Lesson 34.)
7. **Compare with Module 4.** Did the regression model from lesson 35 rank patients just as well? Use its predictions on the same test set as a risk score and compute its AUC.

**Deliver.** At least three figures, for example: the target with the cut-off marked; ROC curves for the models you compared; a calibration plot or an importance plot. A results table of cross-validated and test scores.

**Pitfalls**

- Computing the top-quarter cut-off on all 442 patients. That leaks the test set into the label.
- Choosing the model or the threshold by looking at the test set.
- Reporting accuracy alone when only a quarter of patients are positive.
- Saying a feature "causes" progression. Importance says what the model used, not what causes disease.
- Forgetting the limits: 442 patients, one study, no external validation.

---

## Route B · Choose a curated public dataset

Pick **one** of these datasets and ask your own question of it. Each is real, public and openly licensed, small enough for a laptop (except the last, which needs a download script) and holds no data that could identify a person. Read the dataset's own page before you start: how the data were collected limits what you can claim.

| Dataset | What it holds | Link | Licence |
|---|---|---|---|
| **Heart Disease** (Cleveland, Hungary, Switzerland, Long Beach VA) | 303 Cleveland patients and about 600 more from three other centres; 13 clinical measurements and the result of coronary angiography. | [archive.ics.uci.edu/dataset/45](https://archive.ics.uci.edu/dataset/45/heart+disease) · DOI 10.24432/C52P4X | CC BY 4.0 |
| **Chronic Kidney Disease** | 400 patients, 24 measurements (blood tests, urine tests, history), many missing values. | [archive.ics.uci.edu/dataset/336](https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease) · DOI 10.24432/C5G020 | CC BY 4.0 |
| **Breast Cancer Wisconsin (Diagnostic)** | 569 breast masses, 30 nuclear features from fine-needle aspirates; the Module 4 lessons dataset. | [archive.ics.uci.edu/dataset/17](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic) · DOI 10.24432/C5DW2B; also `sklearn.datasets.load_breast_cancer` | CC BY 4.0 |
| **Palmer Penguins** | 344 penguins of three species from three islands in Antarctica: bill, flipper, body mass, sex, year. | [allisonhorst.github.io/palmerpenguins](https://allisonhorst.github.io/palmerpenguins/) · Gorman et al. (2014) | CC0 |
| **Gene expression cancer RNA-Seq** | 801 tumour samples, 20,531 genes, five cancer types (from the TCGA Pan-Cancer project). | [archive.ics.uci.edu/dataset/401](https://archive.ics.uci.edu/dataset/401/gene+expression+cancer+rna+seq) · DOI 10.24432/C5R88H | CC BY 4.0 |

**Example questions**

- *Heart Disease.* Does a model trained on Cleveland patients still work on patients from Hungary? This is the external validation the course keeps saying is missing.
- *Chronic Kidney Disease.* How much does the way you handle missing values change the result? Compare dropping rows with imputation inside a pipeline.
- *Breast Cancer Wisconsin.* How few features do you need? Or: without the diagnosis, do the masses form natural groups?
- *Palmer Penguins.* Can body measurements tell the three species apart, and which figure shows that most honestly? Is a difference between the sexes the same on every island?
- *Gene expression RNA-Seq.* Do the five cancer types separate on the first principal components, and how few genes does a classifier need?

**Deliver.** A clear question, a dataset documented in `data/README.md` with its citation, at least three figures and a results table, and a fair comparison against a baseline.

**Suggested methods from the course**

- Loading, cleaning and joining: lessons 3 and 4 (*NumPy, pandas and files*; *Cleaning and combining data*).
- Figures: lessons 9 to 16 (*Choosing the right chart* through *Publication-ready export*), especially lessons 10, 11 and 13 on distributions, uncertainty and honest axes, and lesson 15 for omics figures.
- Classification and evaluation: lessons 28 and 29. Cross-validation and leakage: lesson 30. Trees and ensembles: lesson 31. Regression: lesson 32. PCA and clustering: lesson 33. Tuning, calibration and the reporting template: lesson 34.
- Testing your own functions and asking an assistant well: lessons 19 to 21.

**Pitfalls**

- Gene expression data are large (about 20,000 columns). Do not commit the raw file; fetch it with `scripts/get_data.py`. Scale and select genes **inside** a pipeline, or feature selection will leak.
- Heart Disease: the Cleveland file codes missing values as `?`, and the target has five levels (0 to 4). Say how you turned it into a yes/no label and why.
- Chronic Kidney Disease: the data come from one hospital, the classes are unbalanced and some values are typed inconsistently. Clean first, and say what you changed.
- Breast Cancer Wisconsin: the lessons already reached AUC about 0.99. Do not just repeat lesson 34. Ask something new.
- Palmer Penguins: rows with missing sex or measurements. Count them and report what you dropped.
- Any dataset: cite it, keep to its licence, and keep the test set locked.

---

## Route C · Your own question

Bring a question from your own studies or work. You choose the data, as long as it is **public and openly licensed**, or **synthetic** data you generate with a script in `scripts/`.

Good sources: the UCI Machine Learning Repository, the NCBI Gene Expression Omnibus (GEO), the European Bioinformatics Institute (EBI) archives, Our World in Data, the Office for National Statistics, or a dataset published with a paper under an open licence. Check the licence before you start, and record it.

**Deliver.** The same as Route B. If you use synthetic data, also explain how you made it, what you built in, and what you can and cannot learn from it (you will find what you put in).

**Suggested methods.** Any from the course, chosen to fit the question. Not every project needs machine learning. A careful descriptive analysis with honest figures (Module 2) and a tested tool (Module 3) is a fair project. But the report must still compare against something: a baseline, a published value or a simple rule.

**Pitfalls**

- A question too big for 8 to 15 hours. Narrow it until one figure could answer it.
- Data you are not allowed to share, or data that could identify a person. Never use patient records, even "anonymised" ones from work.
- Choosing methods because they sound impressive. Simple and well checked beats complex and unchecked.
- Writing the conclusion before the analysis. Put the expected result in your plan, then report what you found, even if it differs.

---

## For every route: AI use

You may use AI coding assistants, as Module 3 taught (lessons 18 to 26). Work out expected answers first, read before you run, test what comes back, and never paste personal or unpublished data into an online tool. Describe what you used in the **AI use** section of your report: which tool, what for, and how you checked the output. If you used none, say so.
