
# Νόμοι και γεννήτριες

## Χρήση του κώδικα

Το notebook `graphs-degrees-lab.ipynb` μπορεί να τρέξει είτε στο Google Colab είτε τοπικά
σε ένα εικονικό περιβάλλον python (π.χ. με το VS Code).

Το notebook κατεβάζει αυτόματα τα γραφήματα από την συλλογή SNAP. Οι λύσεις των ασκήσεων
βρίσκονται στον φάκελο `snippets` και φορτώνονται με την εντολή `%load` μόνο όταν το
notebook τρέχει τοπικά μέσα στον φάκελο `Lab2`.

### Google Colab

Ανοίξτε το notebook στο https://colab.research.google.com/ (File → Open notebook → GitHub
ή Upload). Δεν χρειάζεται κάποια επιπλέον εγκατάσταση, το notebook εγκαθιστά ό,τι χρειάζεται.

### Χρήση με makefile

Μπορείτε να φτιάξετε το εικονικό περιβάλλον με την χρήση του `Makefile`.

 - Τρέξτε `make` για να φτιάξετε το εικονικό περιβάλλον (`.venv`).
 - Τρέξτε `make bash` για να ξεκινήσετε ένα bash μέσα στο εικονικό περιβάλλον.
 - Τρέξτε `make clean` για να σβήσετε το εικονικό περιβάλλον.

### Χειροκίνητη εγκατάσταση

Χρησιμοποιήστε τις παρακάτω εντολές για να φτιάξετε το εικονικό περιβάλλον python.

```
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name=graphs-degrees-lab
```

### Εκτέλεση

Με το VS Code ανοίξτε τον φάκελο `Lab2`, ανοίξτε το notebook και επιλέξτε ως kernel το
εικονικό περιβάλλον `.venv` (Select Kernel → Python Environments → `.venv`).

Εναλλακτικά, μέσα στο εικονικό περιβάλλον τρέξτε

```
jupyter lab ./graphs-degrees-lab.ipynb
```
