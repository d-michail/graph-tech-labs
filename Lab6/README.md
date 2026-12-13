
# Κατηγοριοποίηση Κόμβων με Γραφο-συνελικτικά Νευρωνικά Δίκτυα

## Χρήση του κώδικα

Το notebook `node-classification-lab.ipynb` χρησιμοποιεί την PyTorch Geometric (PyG) και μπορεί
να τρέξει είτε στο Google Colab είτε τοπικά σε ένα εικονικό περιβάλλον python (π.χ. με το VS Code).

Το notebook κατεβάζει αυτόματα το σύνολο δεδομένων Cora στον φάκελο `data`.

### Google Colab

Ανοίξτε το notebook στο https://colab.research.google.com/ (File → Open notebook → GitHub
ή Upload). Το Colab έχει ήδη εγκατεστημένη την PyTorch και το notebook εγκαθιστά την PyG. Για να
χρησιμοποιήσετε GPU επιλέξτε Runtime → Change runtime type → GPU.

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
python -m ipykernel install --user --name=node-classification-lab
```

Η PyTorch είναι μεγάλη βιβλιοθήκη (αρκετά GB μαζί με τις βιβλιοθήκες CUDA). Αν δεν έχετε
GPU μπορείτε να εγκαταστήσετε την πολύ μικρότερη έκδοση για CPU πριν από το `requirements.txt`:

```
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### Εκτέλεση

Με το VS Code ανοίξτε τον φάκελο `Lab6`, ανοίξτε το notebook και επιλέξτε ως kernel το
εικονικό περιβάλλον `.venv` (Select Kernel → Python Environments → `.venv`).

Εναλλακτικά, μέσα στο εικονικό περιβάλλον τρέξτε

```
jupyter lab ./node-classification-lab.ipynb
```
