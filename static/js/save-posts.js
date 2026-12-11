
document.addEventListener('DOMContentLoaded', function () {

    const saveButtons = document.querySelectorAll('.save-button');

    saveButtons.forEach(button => {

        button.addEventListener('click', async function () {

            const url = button.dataset.url;

            if (!url) {
                console.error('Save URL not found');
                return;
            }

            button.disabled = true;

            try {
                const response = await fetch(url, {
                    method: 'POST',
                    headers: {
                        'X-CSRFToken': getCookie('csrftoken'),
                        'X-Requested-With': 'XMLHttpRequest'
                    }
                });

                if (!response.ok) {
                    throw new Error(`HTTP error: ${response.status}`);
                }

                const data = await response.json();

                if (!data.success) {
                    return;
                }

                const icon = button.querySelector('.save-icon');

                if (data.saved) {

                    button.classList.add('saved');

                    if (icon) {
                        icon.textContent = '▣';
                    }

                } else {

                    button.classList.remove('saved');

                    if (icon) {
                        icon.textContent = '▢';
                    }

                    // Remove post from Saved Posts page
                    if (button.dataset.removeOnUnsave === 'true') {

                        const post = button.closest('.community-post');

                        if (post) {
                            post.remove();
                        }

                        // Update saved posts counter
                        const savedCount = document.querySelector('.saved-count');

                        if (savedCount) {
                            const currentCount = document.querySelectorAll('.community-post').length;

                            savedCount.textContent = `${currentCount} SAVED`;
                        }

                        // Show empty state
                        const feed = document.querySelector('.community-feed');

                        if (feed && feed.children.length === 0) {

                            feed.outerHTML = `
                                <div class="empty-feed comic-panel">
                                    <h3>NO SAVED POSTS YET!</h3>
                                    <p>
                                        Posts you save will appear here.
                                        Explore the MarvelSpace community!
                                    </p>
                                    <a href="/">EXPLORE POSTS</a>
                                </div>
                            `;

                        }

                        return;
                    }

                }

            } catch (error) {

                console.error('Save error:', error);

            } finally {

                button.disabled = false;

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
