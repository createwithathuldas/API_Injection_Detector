document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('upload-form');
    const fileInput = document.getElementById('file-input');
    const uploadStatus = document.getElementById('upload-status');

    if (form) {
        form.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData();
            formData.append('file', fileInput.files[0]);

            try {
                uploadStatus.textContent = 'Uploading...';
                const response = await fetch('/upload', {
                    method: 'POST',
                    body: formData
                });

                if (response.ok) {
                    const data = await response.json();
                    if (data && data.redirect) {
                        // Navigate the whole page to the results URL so the browser
                        // shows the correct address and a subsequent refresh works.
                        window.location.href = data.redirect;
                        return;
                    }

                    uploadStatus.textContent = 'Upload succeeded but no redirect URL returned.';
                    uploadStatus.className = 'error';
                } else {
                    const errText = await response.text();
                    uploadStatus.textContent = 'Upload failed. ' + (errText || 'Please try again.');
                    uploadStatus.className = 'error';
                }
            } catch (error) {
                console.error('Error:', error);
                uploadStatus.textContent = 'An error occurred. Please try again.';
                uploadStatus.className = 'error';
            }
        });
    }

    // Add drag and drop functionality
    const dropZone = document.getElementById('drop-zone');
    if (dropZone) {
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            dropZone.addEventListener(eventName, preventDefaults, false);
        });

        function preventDefaults(e) {
            e.preventDefault();
            e.stopPropagation();
        }

        ['dragenter', 'dragover'].forEach(eventName => {
            dropZone.addEventListener(eventName, highlight, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropZone.addEventListener(eventName, unhighlight, false);
        });

        function highlight(e) {
            dropZone.classList.add('highlight');
        }

        function unhighlight(e) {
            dropZone.classList.remove('highlight');
        }

        dropZone.addEventListener('drop', handleDrop, false);

        function handleDrop(e) {
            const dt = e.dataTransfer;
            const files = dt.files;
            fileInput.files = files;
        }
    }
});