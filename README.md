# ScamShield
Air University, Cyber Security, Probability & Statistics. Project 7, Scam SMS in Pakistan.

Can a classifier recognize a scam type absent from training? This student research app analyzes Roman Urdu and English SMS locally. Use redacted examples only. A low score cannot authenticate a sender.

![Dashboard with category validation results](gcr0.jpg)

## Run
Download the repository ZIP, extract all files and open index.html in Chrome or Edge. No installation is required. An optional local server opens the default browser with Python 3.

```powershell
py -3 .\launch.py
```

Use SMS scanner for a single example, Batch scan for newline-separated text and Statistics for word counts. Evaluation offers 16 category folds and a separate 203-row teaching split. AI vs you shows the language-model comparison and an optional student quiz.

![Scanner](gcr3.jpg)
![Word statistics](gcr2.jpg)

## Evaluation
The 1,000 messages include 405 phishing and 595 legitimate rows. Each validation round excludes one of 16 source categories from training. Threshold 0.50. Categories approximate templates. The live character model refits on the complete release.

| Classifier | Accuracy | False alarms | Misses |
|---|---:|---:|---:|
| Multinomial Naive Bayes |75.2%|237|11|
| Word TF-IDF logistic |90.5%|57|38|
| Character TF-IDF logistic |96.6%|8|26|

The character model missed all 11 wrong-number refund scams. Separate keyword warnings do not affect the scores. These results apply to this workbook only.

![Confusion matrix](gcr7.jpg)

## LLM vs classifier
Python seed 20261220 selects 100 rows without replacement. llm-input.csv contains only sample positions and masked texts. ChatGPT in the project conversation chose the phishing positions saved in chatgpt-positive.txt. compare.py joins them to the hidden columns and category-excluded scores. paired.csv records 1 for phishing and 0 for legitimate. ChatGPT matched 100 reference labels, Naive Bayes 75, word logistic 90 and character logistic 96. Prior project context and repeated texts (84 distinct) limit this single comparison. It is not a fresh independent API experiment.

![Comparison](gcr8.jpg)

## Rebuild from this folder
Python 3.11 or 3.12 and Node 18+ for the optional check.

```sh
python -m pip install -r requirements.txt
python train.py
python sample.py
python compare.py
node verify.cjs
```

train.py refits the classifiers and writes validation.csv, check20.csv and index.html. compare.py replays saved model decisions. The summary copy, benchmark assertions and charts target this dataset only. The static demo does not send SMS to any external model.

## Data, license and limitations
G. Siddiq (2026), [Roman Urdu Phishing SMS Dataset for Smishing Detection Research](https://doi.org/10.5281/zenodo.21810885), v1.0.0, Zenodo. Downloaded 20 December 2026. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include digit masking and URL replacement in both text fields, derived feature counts, predictions and study partitions. The workbook retains all 1,000 records with 673 distinct masked texts and 475 distinct normalized strings. Neither real-inbox provenance nor national representativeness is established.

To recreate sms.xlsx from the original file, keep the original outside this repository and run python prepare.py /path/to/phishing_dataset_1000.xlsx before training. The script checks the source checksum first.

ChatGPT assisted with code, documentation, evaluation and LLM classifications. The [awareness visual](06-Awareness.png) uses this analysis and [FTC guidance](https://consumer.ftc.gov/articles/how-avoid-scam).
