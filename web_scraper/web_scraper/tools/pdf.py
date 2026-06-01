import PyPDF2, os
from pathlib import Path


def extract_text_from_pdf(file_path: str, output_dir: str):
    if not file_path.endswith(".pdf"):
        print(
            f"The file path {file_path} is not a PDF file. Please check and try again."
        )

    file_path_object = Path(file_path)
    output_path = Path(output_dir).joinpath(f"{file_path_object.stem}.txt")

    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for i, page in enumerate(reader.pages):
            output_path.write_text(data=f"--- Page {i + 1} ---")
            output_path.write_text(data=page.extract_text())
