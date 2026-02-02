# iLovePDF Clone

A simplified, functional clone of iLovePDF built with FastAPI and vanilla HTML/CSS/JS.

## Features

- **Merge PDF**: Combine multiple PDFs into one.
- **Split PDF**: Extract specific pages or split all pages into separate files.
- **Organize PDF**: Rotate pages and remove unwanted pages.

## Project Structure

```
/
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── services/        # PDF processing logic
│   ├── routers/         # API endpoints
│   ├── static/          # CSS, JS
│   └── templates/       # HTML Templates
├── requirements.txt
└── README.md
```

## Setup and Run

1.  **Install Python 3.8+**
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the server**:
    ```bash
    uvicorn app.main:app --reload
    ```
4.  **Open in browser**:
    Go to [http://localhost:8000](http://localhost:8000)

## Usage

- **Merge**: Drag and drop multiple PDFs. Click "Merge PDFs".
- **Split**: Upload a PDF. Choose "Extract" (e.g., "1,3-5") or "Split all".
- **Organize**: Upload a PDF. Enter rotation (e.g., "1:90" to rotate page 1 by 90 degrees) or pages to remove (e.g., "2").

## Notes

- Files are stored temporarily in `app/uploads` and `app/downloads`.
- This is an MVP and does not include automatic cleanup (files persist until manually deleted or server restart if configured).
