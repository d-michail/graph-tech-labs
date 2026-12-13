
# Εργαστήριο

## Χρήση του κώδικα

### Χειροκίνηση Εγκατάσταση

Χρησιμοποιήστε τον παρακάτω κώδικα για να φτιάξετε ένα εικονικό περιβάλλον python και 
να ξεκινήσετε ένα jupyter notebook.

```
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install ipykernel
python -m ipykernel install --user --name=community-detection-lab
jupyter-notebook ./community-detection-lab.ipynb
```

### Χρήση με makefile

Μπορείτε να τρέξετε με την χρήση του `makefile.`

 - Τρέξτε `make` για να φτιάξετε το εικονικό περιβάλλον.
 - Τρέξτε `make bash` για να ξεκινήσετε ένα bash μέσα στο εικονικό περιβάλλον
 - Τρέξτε `make clean` για να σβήσετε τα πάντα to remove everything

Άρα

```
make bash 
jupyter-notebook ./community-detection-lab.ipynb
```

