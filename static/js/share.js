document.addEventListener('DOMContentLoaded', function () {

    const shareButtons = document.querySelectorAll('[data-share-url]');

    shareButtons.forEach(button => {

        button.addEventListener('click', async function () {

            const url = this.dataset.shareUrl;

            try {

                await navigator.clipboard.writeText(url);

                const originalText = this.innerHTML;

                this.textContent = '✓ LINK COPIED!';

                setTimeout(() => {
                    this.innerHTML = originalText;
                }, 2000);

            } catch (error) {

                console.error('Could not copy link:', error);

            }

        });

    });

});