import pytest
from fastapi.testclient import TestClient
from app.main import app
import os
from pypdf import PdfWriter

client = TestClient(app)


def create_dummy_pdf(filename, pages=1):
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=100, height=100)
    with open(filename, "wb") as f:
        writer.write(f)
    return filename

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "iLovePDF Clone" in response.text

def test_upload_and_merge():
    pdf1 = create_dummy_pdf("test1.pdf")
    pdf2 = create_dummy_pdf("test2.pdf")
    
    try:
        with open(pdf1, "rb") as f1, open(pdf2, "rb") as f2:
            files = [
                ("files", ("test1.pdf", f1, "application/pdf")),
                ("files", ("test2.pdf", f2, "application/pdf"))
            ]
            response = client.post("/api/upload", files=files)
            assert response.status_code == 200
            data = response.json()
            assert len(data["files"]) == 2
            paths = [f["path"] for f in data["files"]]
            
        
        response = client.post("/api/merge", data={"file_paths": str(paths).replace("'", '"')})
        assert response.status_code == 200
        download_url = response.json()["download_url"]
        
       
        response = client.get(download_url)
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/pdf"
        
    finally:
        if os.path.exists(pdf1): os.remove(pdf1)
        if os.path.exists(pdf2): os.remove(pdf2)

def test_split():
    pdf = create_dummy_pdf("test_split.pdf", pages=5)
    try:
        # Upload
        with open(pdf, "rb") as f:
            response = client.post("/api/upload", files=[("files", ("test_split.pdf", f, "application/pdf"))])
            path = response.json()["files"][0]["path"]
            
        # Split Extract
        response = client.post("/api/split", data={"file_path": path, "mode": "extract", "ranges": "1,3-5"})
        assert response.status_code == 200
        
    finally:
        if os.path.exists(pdf): os.remove(pdf)
