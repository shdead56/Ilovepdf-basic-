from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from typing import List
import shutil
import os
import json
from app.services import pdf_service

router = APIRouter()

UPLOAD_DIR = "app/uploads"
DOWNLOAD_DIR = "app/downloads"

@router.post("/upload")
async def upload_files(files: List[UploadFile] = File(...)):
    saved_files = []
    for file in files:
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        saved_files.append({"filename": file.filename, "path": file_path})
    return {"files": saved_files}

@router.post("/merge")
async def merge_files(file_paths: str = Form(...)):
    # file_paths is a JSON string of list of paths
    paths = json.loads(file_paths)
    try:
        output_filename = pdf_service.merge_pdfs(paths)
        return {"download_url": f"/api/download/{output_filename}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/split")
async def split_file(file_path: str = Form(...), mode: str = Form(...), ranges: str = Form(None)):
    try:
        output_filename = pdf_service.split_pdf(file_path, mode, ranges)
        return {"download_url": f"/api/download/{output_filename}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/organize")
async def organize_file(file_path: str = Form(...), actions: str = Form(...)):
    # actions: JSON string: {"rotate": {0: 90}, "remove": [1, 2]}
    actions_dict = json.loads(actions)
    try:
        # We might need to chain these if both are present, but for now let's assume one or the other or handle sequentially
        # Ideally, we should rebuild the PDF once applying all changes.
        # For MVP, let's implement a 'modify' function in service that takes the actions.
        # But since I defined rotate and remove separately, let's just do one for now or chain them.
        
        current_path = file_path
        
        if "rotate" in actions_dict and actions_dict["rotate"]:
            output_filename = pdf_service.rotate_pdf(current_path, actions_dict["rotate"])
            current_path = os.path.join(DOWNLOAD_DIR, output_filename)
            
        if "remove" in actions_dict and actions_dict["remove"]:
            # If we rotated, current_path is the new file.
            # Note: page indices might shift if we removed first? 
            # Actually, usually UI sends original indices. If we remove, indices change.
            # For MVP, let's assume the user does one set of operations. 
            # Or better, the service should handle "rebuild from these pages with these rotations".
            # Let's stick to simple sequential for now, but be aware of index shift if removing first.
            # Safest is to rotate first (indices don't change), then remove.
            output_filename = pdf_service.remove_pages(current_path, actions_dict["remove"])
            current_path = os.path.join(DOWNLOAD_DIR, output_filename)
            
        return {"download_url": f"/api/download/{os.path.basename(current_path)}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/download/{filename}")
async def download_file(filename: str):
    file_path = os.path.join(DOWNLOAD_DIR, filename)
    if os.path.exists(file_path):
        return FileResponse(file_path, filename=filename)
    raise HTTPException(status_code=404, detail="File not found")
