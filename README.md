# Digital card · Γιώργος Γκαραρίζος

Η ψηφιακή κάρτα, στο https://gararizosgeorge.com (GitHub Pages).

- `index.html`: η κεντρική σελίδα (υπηρεσίες, τιμές, όροι, επικοινωνία).
- `brief.html`: η σελίδα «Φτιάξτε το πακέτο σας», με ενδεικτική προσφορά και shot list σε PDF.
- `studio.html`: το συμφωνητικό. Είναι κρυπτογραφημένο (AES-256) και ανοίγει μόνο με τον κωδικό, ο οποίος δεν υπάρχει στο repo.

Η σελίδα δεν χρησιμοποιεί cookies και δεν συλλέγει στοιχεία.
Το email επικοινωνίας ορίζεται στη γραμμή `window.CONTACT_EMAIL` κοντά στην αρχή του `brief.html`.
- `CNAME`: το domain του site. Μην το σβήσετε.

## Security

Each page carries a Content-Security-Policy that allows only its own inline scripts, by hash. After editing any `<script>` in a page, run `python3 tools/update-csp.py` before publishing, or the browser will block the changed script.
