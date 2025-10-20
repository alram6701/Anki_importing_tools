from pptx import Presentation
import csv
import re
from pptx.enum.shapes import PP_PLACEHOLDER

def pptx_to_csv(pptx_file, csv_file, append=False):
    prs = Presentation(pptx_file)

    mode = "a" if append else "w"

    with open(csv_file, mode=mode, newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        # Only write the header if we're creating a new file
        if not append:
            writer.writerow(["Word", "Definition"])

        for slide in prs.slides:
            for shape in slide.shapes:
                if not shape.has_text_frame:
                    continue

                # Skip titles
                if shape.is_placeholder and shape.placeholder_format.type == PP_PLACEHOLDER.TITLE:
                    continue

                for paragraph in shape.text_frame.paragraphs:
                    text = paragraph.text.strip()
                    if "=" in text:
                        word, definition = map(str.strip, text.split("=", 1))

                        # Split if multiple entries separated by >=3 spaces
                        parts = re.split(r'\s{3,}', definition)

                        if len(parts) == 1:
                            writer.writerow([word, definition])
                        else:
                            writer.writerow([word, parts[0].strip()])
                            for extra in parts[1:]:
                                if "=" in extra:
                                    w, d = map(str.strip, extra.split("=", 1))
                                    writer.writerow([w, d])

if __name__ == "__main__":
    pptx_to_csv(
        "Adjectives, Tastes, Colors.pptx",
        "ANki_Adjectives_Tastes_Colors.csv",
        append=False
    )
    pptx_to_csv(
        "W.7 Nepali Word Formation - Nouns 7.pptx",
        "ANki_Adjectives_Tastes_Colors.csv",
        append=True
    )
