
# Τα βασικά των γραφημάτων με την NetworkX

## Χρήση του κώδικα

### Χειροκίνηση Εγκατάσταση

Χρησιμοποιήστε τον παρακάτω κώδικα για να φτιάξετε ένα εικονικό περιβάλλον python και 
να ξεκινήσετε ένα jupyter notebook.

```
python3 -m venv graph-tech-labs
source graph-tech-labs/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install ipykernel
python -m ipykernel install --user --name=graph-tech-labs
jupyter-notebook ./graphs-intro-lab.ipynb
```

### Χρήση με makefile

Μπορείτε να τρέξετε με την χρήση του `makefile.`

 - Τρέξτε `make` για να φτιάξετε το εικονικό περιβάλλον.
 - Τρέξτε `make bash` για να ξεκινήσετε ένα bash μέσα στο εικονικό περιβάλλον
 - Τρέξτε `make clean` για να σβήσετε τα πάντα

Άρα

```
make bash 
jupyter-notebook ./graphs-intro-lab.ipynb
```

