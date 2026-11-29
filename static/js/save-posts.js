
document.addEventListener('DOMContentLoaded', function () {

    const saveButtons = document.querySelectorAll('.save-button');

    saveButtons.forEach(button => {

        button.addEventListener('click', async function () {

            const url = button.dataset.url;

            try {
                const response = await fetch(url, {
                    method: 'POST',
                    headers: {
                        'X-CSRFToken': getCookie('csrftoken'),
                        'X-Requested-With': 'XMLHttpRequest'
                    }
                });

                const data = await response.json();

                if (!data.success) {
                    return;
                }

                const icon = button.querySelector('.save-icon');

                if (data.saved) {
                    button.classList.add('saved');
                    icon.textContent = '▣';
                } else {
                    button.classList.remove('saved');
                    icon.textContent = '▢';
                }

            } catch (error) {
                console.error('Save error:', error);
            }

        });

    });

    function getCookie(name) {
        const cookies = document.cookie.split(';');

        for (let cookie of cookies) {
            cookie = cookie.trim();

            if (cookie.startsWith(name + '=')) {
                return decodeURIComponent(
                    cookie.substring(name.length + 1)
                );
            }
        }

        return null;
    }

});
