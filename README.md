# Digital card · Γιώργος Γκαραρίζος

Η ψηφιακή κάρτα, στο https://gararizosgeorge.com (GitHub Pages).

- `index.html`: το portfolio (δουλειές, πελάτες, σχετικά, υπηρεσίες, επικοινωνία).
- `p/`: ιδιωτικές σελίδες, κρυπτογραφημένες (AES-256). Ανοίγουν μόνο με τον ακριβή σύνδεσμο, που δεν υπάρχει στο repo. Δείτε `tools/private.py`.
- `brief.html`: ενημερώνει όσους έχουν παλιό σύνδεσμο.
- `work/`: εξώφυλλα και βίντεο. Τα βίντεο είναι κρυπτογραφημένα σε μικρά κομμάτια.

Η σελίδα δεν χρησιμοποιεί cookies και δεν συλλέγει στοιχεία.
- `CNAME`: το domain του site. Μην το σβήσετε.

## Security

Each page carries a Content-Security-Policy that allows only its own inline scripts, by hash. After editing any `<script>` in a page, run `python3 tools/update-csp.py` before publishing, or the browser will block the changed script.
