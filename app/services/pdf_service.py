import os
from pypdf import PdfReader, PdfWriter
import uuid

UPLOAD_DIR = "app/uploads"
DOWNLOAD_DIR = "app/downloads"

def get_unique_filename(extension=".pdf"):
    return f"{uuid.uuid4()}{extension}"

def merge_pdfs(file_paths: list[str]) -> str:
    writer = PdfWriter()
    for path in file_paths:
        reader = PdfReader(path)
        for page in reader.pages:
            writer.add_page(page)
    
    output_filename = get_unique_filename()
    output_path = os.path.join(DOWNLOAD_DIR, output_filename)
    with open(output_path, "wb") as f:
        writer.write(f)
    return output_filename

def split_pdf(file_path: str, mode: str, ranges: str = None) -> str:
    # mode: 'extract' (specific pages) or 'split' (all pages)
    # ranges: "1,3-5" (1-based index)
    
    reader = PdfReader(file_path)
    output_filename = get_unique_filename(".zip") # Placeholder if we zip multiple files
    # For MVP, let's just support extracting a range to a single PDF for simplicity first, 
    # or returning a single PDF if it's a simple split. 
    # If 'split' means 'split into individual pages', we need to zip them.
    
    if mode == 'split_all':
        # Split all pages into separate files and zip them
        import zipfile
        zip_filename = get_unique_filename(".zip")
        zip_path = os.path.join(DOWNLOAD_DIR, zip_filename)
        
        with zipfile.ZipFile(zip_path, 'w') as zf:
            for i, page in enumerate(reader.pages):
                writer = PdfWriter()
                writer.add_page(page)
                page_filename = f"page_{i+1}.pdf"
                temp_pdf_path = os.path.join(DOWNLOAD_DIR, page_filename)
                with open(temp_pdf_path, "wb") as f:
                    writer.write(f)
                zf.write(temp_pdf_path, page_filename)
                os.remove(temp_pdf_path)
        return zip_filename

    elif mode == 'extract':
        # Extract specific range to a single PDF
        writer = PdfWriter()
        # Parse ranges "1,3-5"
        # 1-based to 0-based
        pages_to_keep = set()
        parts = ranges.split(',')
        for part in parts:
            if '-' in part:
                start, end = map(int, part.split('-'))
                for p in range(start, end + 1):
                    pages_to_keep.add(p - 1)
            else:
                pages_to_keep.add(int(part) - 1)
        
        for i in sorted(list(pages_to_keep)):
            if 0 <= i < len(reader.pages):
                writer.add_page(reader.pages[i])
        
        output_filename = get_unique_filename()
        output_path = os.path.join(DOWNLOAD_DIR, output_filename)
        with open(output_path, "wb") as f:
            writer.write(f)
        return output_filename
    
    return None

def rotate_pdf(file_path: str, rotation_map: dict) -> str:
    # rotation_map: {page_index (0-based): angle (90, 180, 270)}
    reader = PdfReader(file_path)
    writer = PdfWriter()
    
    for i, page in enumerate(reader.pages):
        if str(i) in rotation_map:
            page.rotate(rotation_map[str(i)])
        writer.add_page(page)
        
    output_filename = get_unique_filename()
    output_path = os.path.join(DOWNLOAD_DIR, output_filename)
    with open(output_path, "wb") as f:
        writer.write(f)
    return output_filename

def remove_pages(file_path: str, pages_to_remove: list[int]) -> str:
    # pages_to_remove: list of 0-based indices
    reader = PdfReader(file_path)
    writer = PdfWriter()
    
    for i, page in enumerate(reader.pages):
        if i not in pages_to_remove:
            writer.add_page(page)
            
    output_filename = get_unique_filename()
    output_path = os.path.join(DOWNLOAD_DIR, output_filename)
    with open(output_path, "wb") as f:
        writer.write(f)
    return output_filename
