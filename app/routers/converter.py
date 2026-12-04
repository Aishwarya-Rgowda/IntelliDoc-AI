"""High-fidelity, editable PDF-to-DOCX conversion endpoint."""
from __future__ import annotations

import tempfile
from pathlib import Path

import fitz
from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import Response
from pdf2docx import Converter

router = APIRouter(prefix="/api/convert", tags=["Conversion"])
MAX_PDF_BYTES = 50 * 1024 * 1024
MAX_PAGES = 150


def _convert_pdf(source: Path, destination: Path) -> int:
    with fitz.open(source) as document:
        if document.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")
        page_count = document.page_count
        if page_count < 1:
            raise ValueError("The PDF has no pages.")
        if page_count > MAX_PAGES:
            raise ValueError(f"Please use a PDF with {MAX_PAGES} pages or fewer.")
    converter = Converter(str(source))
    try:
        converter.convert(str(destination), start=0, end=None)
    finally:
        converter.close()
    if not destination.exists() or destination.stat().st_size == 0:
        raise ValueError("The converter could not create a Word document.")
    return page_count


@router.post("/pdf-to-word")
async def pdf_to_word(file: UploadFile = File(...)):
    filename = file.filename or "document.pdf"
    if not filename.lower().endswith(".pdf") or file.content_type not in {
        "application/pdf", "application/octet-stream", None
    }:
        raise HTTPException(status_code=415, detail="Please upload a PDF file.")
    data = await file.read(MAX_PDF_BYTES + 1)
    if len(data) > MAX_PDF_BYTES:
        raise HTTPException(status_code=413, detail="PDF must be 50 MB or smaller.")
    if not data.startswith(b"%PDF-"):
        raise HTTPException(status_code=415, detail="This file is not a valid PDF.")
    try:
        with tempfile.TemporaryDirectory(prefix="intellidoc-convert-") as folder:
            source = Path(folder) / "source.pdf"
            destination = Path(folder) / "converted.docx"
            source.write_bytes(data)
            try:
                page_count = await run_in_threadpool(_convert_pdf, source, destination)
            except (ValueError, RuntimeError) as exc:
                raise HTTPException(status_code=422, detail=str(exc)) from exc
            output_name = Path(filename).stem[:100] + ".docx"
            payload = destination.read_bytes()
            return Response(
                content=payload,
                media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                headers={"Content-Disposition": f'attachment; filename="{output_name}"'},
            )
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=422, detail="Conversion failed. This PDF may use unsupported fonts, encoding, or layout.") from exc
