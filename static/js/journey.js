document.addEventListener('DOMContentLoaded', function () {

    const progressBars = document.querySelectorAll(
        '.mission-progress-fill'
    );

    progressBars.forEach(function (bar) {

        const progress = Number(bar.dataset.progress);

        bar.style.width = `${progress}%`;

    });

});