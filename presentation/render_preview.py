"""Render the deck and a contact sheet for visual review, not slide authoring."""
from pathlib import Path
import pymupdf

HERE = Path(__file__).resolve().parent


def main():
    out = HERE / "preview"
    out.mkdir(exist_ok=True)
    with pymupdf.open(HERE / "slides.pdf") as deck:
        sheet = pymupdf.open()
        contact = sheet.new_page(width=960, height=((len(deck) + 2) // 3) * 205)
        for i, page in enumerate(deck):
            page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5)).save(
                out / f"slide_{i+1:02d}.png"
            )
            column, row = i % 3, i // 3
            contact.show_pdf_page(
                pymupdf.Rect(column * 320 + 5, row * 205 + 5,
                             column * 320 + 315, row * 205 + 180), deck, i
            )
            contact.insert_text((column * 320 + 10, row * 205 + 195), str(i+1), fontsize=10)
        contact.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5)).save(out / "contact_sheet.png")
        sheet.close()
        print(f"Rendered {len(deck)} slides to {out}")


if __name__ == "__main__":
    main()

