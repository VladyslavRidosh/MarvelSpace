
document.addEventListener('DOMContentLoaded', function () {

    const modal = document.getElementById('commentsModal');
    const modalList = document.getElementById('commentsModalList');
    const modalForm = document.getElementById('commentsModalForm');

    if (!modal || !modalList || !modalForm) {
        return;
    }

    const textarea = modalForm.querySelector('textarea');

    // OPEN COMMENTS MODAL

    document.querySelectorAll('[data-comments-open]').forEach(button => {

        button.addEventListener('click', function () {

            const post = this.closest('[data-post-id]');

            if (!post) {
                return;
            }

            const postId = post.dataset.postId;
            const comments = post.querySelectorAll('.comment-data');

            modalList.innerHTML = '';

            if (comments.length === 0) {

                const emptyMessage = document.createElement('p');
                emptyMessage.className = 'comments-empty';
                emptyMessage.textContent = 'No comments yet. Be the first!';

                modalList.appendChild(emptyMessage);

            } else {

                comments.forEach(comment => {

                    const item = document.createElement('div');
                    item.className = 'comment-item';

                    const author = document.createElement('div');
                    author.className = 'comment-author';

                    const profileLink = document.createElement('a');
                    profileLink.href = comment.dataset.profileUrl;

                    if (comment.dataset.avatar) {

                        const avatar = document.createElement('img');
                        avatar.src = comment.dataset.avatar;
                        avatar.alt = comment.dataset.username;
                        avatar.className = 'comment-avatar';

                        profileLink.appendChild(avatar);

                    } else {

                        const placeholder = document.createElement('div');
                        placeholder.className = 'comment-avatar-placeholder';
                        placeholder.textContent = comment.dataset.username.charAt(0).toUpperCase();

                        profileLink.appendChild(placeholder);
                    }

                    const content = document.createElement('div');
                    content.className = 'comment-content';

                    const username = document.createElement('strong');
                    const usernameLink = document.createElement('a');

                    usernameLink.href = comment.dataset.profileUrl;
                    usernameLink.textContent = comment.dataset.username;

                    username.appendChild(usernameLink);

                    const text = document.createElement('p');
                    text.textContent = comment.dataset.text;

                    const time = document.createElement('span');
                    time.className = 'comment-time';
                    time.textContent = comment.dataset.time;

                    content.appendChild(username);
                    content.appendChild(text);
                    content.appendChild(time);

                    author.appendChild(profileLink);
                    author.appendChild(content);

                    item.appendChild(author);

                    modalList.appendChild(item);

                });

            }

            modalForm.action = this.dataset.commentsUrl;

            modal.classList.add('active');
            document.body.classList.add('comments-modal-open');

        });

    });


    // CLOSE COMMENTS MODAL

    modal.querySelectorAll('[data-comments-close]').forEach(element => {

        element.addEventListener('click', closeModal);

    });

    function closeModal() {

        modal.classList.remove('active');
        document.body.classList.remove('comments-modal-open');

    }


    // CLOSE WITH ESCAPE

    document.addEventListener('keydown', function (event) {

        if (event.key === 'Escape' && modal.classList.contains('active')) {
            closeModal();
        }

    });


    // CLEAR FORM AFTER SUBMISSION

    modalForm.addEventListener('submit', function () {

        if (textarea.value.trim() === '') {
            return;
        }

    });

});
