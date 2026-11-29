
document.addEventListener('DOMContentLoaded', function () {

    const progressBar = document.getElementById('storyProgress');
    const nextButton = document.querySelector('.story-next');
    const closeButton = document.querySelector('.story-close');
    const video = document.querySelector('.story-content');

    if (!progressBar || !closeButton) {
        return;
    }

    const IMAGE_DURATION = 5000;

    let timer = null;

    function goNext() {
        if (nextButton) {
            window.location.href = nextButton.href;
        } else {
            window.location.href = closeButton.href;
        }
    }

    function startProgress(duration) {

        progressBar.style.transition = 'none';
        progressBar.style.width = '0%';

        requestAnimationFrame(function () {
            requestAnimationFrame(function () {
                progressBar.style.transition =
                    `width ${duration}ms linear`;

                progressBar.style.width = '100%';
            });
        });

        clearTimeout(timer);

        timer = setTimeout(function () {
            goNext();
        }, duration);
    }

    // IMAGE STORY
    if (!video || video.tagName !== 'VIDEO') {

        startProgress(IMAGE_DURATION);

        return;
    }

    // VIDEO STORY
    video.addEventListener('ended', function () {
        clearTimeout(timer);
        goNext();
    });

    video.addEventListener('loadedmetadata', function () {

        if (Number.isFinite(video.duration) && video.duration > 0) {
            startProgress(video.duration * 1000);
        } else {
            startProgress(IMAGE_DURATION);
        }

    }, { once: true });

    // Fallback if video metadata cannot be loaded
    if (video.readyState >= 1) {

        if (Number.isFinite(video.duration) && video.duration > 0) {
            startProgress(video.duration * 1000);
        } else {
            startProgress(IMAGE_DURATION);
        }

    }

});
