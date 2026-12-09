
import pymupdf

from security import (
    MAX_FILE_SIZE,
    MAX_PDF_PAGES
)


MAX_EXTRACTED_CHARACTERS = 200000


def extract_text(pdf_file):

    pdf_file.stream.seek(0)

    file_data = pdf_file.read(MAX_FILE_SIZE + 1)

    if not file_data:

        raise ValueError(
            "The PDF file is empty."
        )

    if len(file_data) > MAX_FILE_SIZE:

        raise ValueError(
            "PDF size must not exceed 5 MB."
        )

    text_parts = []

    total_characters = 0

    try:

        with pymupdf.open(
            stream=file_data,
            filetype="pdf"
        ) as document:

            if not document.is_pdf:

                raise ValueError(
                    "Invalid PDF document."
                )

            if document.needs_pass:

                raise ValueError(
                    "Password-protected PDFs are not supported."
                )

            if len(document) > MAX_PDF_PAGES:

                raise ValueError(
                    "PDF must not exceed 30 pages."
                )

            for page in document:

                page_text = page.get_text()

                total_characters += len(page_text)

                if total_characters > MAX_EXTRACTED_CHARACTERS:

                    raise ValueError(
                        "The PDF contains too much text."
                    )

                text_parts.append(page_text)

    except ValueError:

        raise

    except Exception:

        raise ValueError(
            "Unable to read the PDF. It may be corrupted."
        )

    text = "\n".join(text_parts).strip()

    if not text:

        raise ValueError(
            "No readable text found. "
            "Please upload a text-based PDF resume."
        )

    return text
