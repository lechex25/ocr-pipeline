# ocr-pipeline

Watches `./inbox` for scanned invoices, runs OCR and sends the text to the shared LLM gateway for field extraction.

    docker compose up -d
    cp scan.pdf inbox/

Results land in `./out` as JSON.
