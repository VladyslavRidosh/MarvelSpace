
const captionInput = document.getElementById('id_caption');
const captionCounter = document.getElementById('caption-counter');
const previewCaption = document.getElementById('preview-caption');

const fileInput = document.getElementById('id_files');
const previewMedia = document.getElementById('preview-media');

// CAPTION LIVE PREVIEW

if (captionInput) {
    captionInput.addEventListener('input', () => {
        previewCaption.textContent = captionInput.value;
        captionCounter.textContent = captionInput.value.length;
    });
}

// REMOVE CURRENT MEDIA

const deleteCheckboxes = document.querySelectorAll(
    '.delete-media-checkbox'
);

deleteCheckboxes.forEach(checkbox => {
    checkbox.addEventListener('change', () => {
        const mediaItem = checkbox.closest('.current-media-item');

        if (mediaItem) {
            mediaItem.classList.toggle(
                'marked-for-deletion',
                checkbox.checked
            );
        }
    });
});

// NEW MEDIA LIVE PREVIEW

if (fileInput) {
    fileInput.addEventListener('change', () => {
        previewMedia.innerHTML = '';

        const files = Array.from(fileInput.files);

        files.forEach(file => {
            const url = URL.createObjectURL(file);

            if (file.type.startsWith('image/')) {
                const image = document.createElement('img');

                image.src = url;
                image.alt = 'New post image';

                previewMedia.appendChild(image);
            }

            else if (file.type.startsWith('video/')) {
                const video = document.createElement('video');

                video.src = url;
                video.controls = true;

                previewMedia.appendChild(video);
            }
        });
    });
}
