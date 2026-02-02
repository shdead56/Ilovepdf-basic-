// Common file handling logic

function setupDropZone(dropZoneId, fileInputId, onFilesSelected) {
    const dropZone = document.getElementById(dropZoneId);
    const fileInput = document.getElementById(fileInputId);

    if (!dropZone || !fileInput) return;

    dropZone.addEventListener('click', () => fileInput.click());

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragover');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        if (e.dataTransfer.files.length) {
            fileInput.files = e.dataTransfer.files;
            onFilesSelected(e.dataTransfer.files);
        }
    });

    fileInput.addEventListener('change', () => {
        if (fileInput.files.length) {
            onFilesSelected(fileInput.files);
        }
    });
}

async function uploadFiles(files) {
    const formData = new FormData();
    for (let i = 0; i < files.length; i++) {
        formData.append('files', files[i]);
    }

    const response = await fetch('/api/upload', {
        method: 'POST',
        body: formData
    });

    if (!response.ok) throw new Error('Upload failed');
    return await response.json();
}

function showLoader() {
    const loader = document.querySelector('.loader');
    if (loader) loader.style.display = 'block';
}

function hideLoader() {
    const loader = document.querySelector('.loader');
    if (loader) loader.style.display = 'none';
}

function showDownloadLink(url, filename) {
    const container = document.getElementById('result-container');
    container.innerHTML = `
        <div style="text-align: center; margin-top: 2rem;">
            <h3>Success!</h3>
            <a href="${url}" class="btn-primary" download="${filename}">Download File</a>
        </div>
    `;
    container.style.display = 'block';
}
