document.addEventListener('DOMContentLoaded', function () {

    // NOTIFICATIONS

    const notificationsLink = document.querySelector(
        '.sidebar-link[data-notifications-api]'
    );

    async function updateNotifications() {

        if (!notificationsLink) {
            return;
        }

        const apiUrl = notificationsLink.dataset.notificationsApi;

        try {
            const response = await fetch(apiUrl);

            if (!response.ok) {
                return;
            }

            const data = await response.json();

            let badge = notificationsLink.querySelector(
                '.notification-badge'
            );

            if (data.unread_count > 0) {

                if (!badge) {
                    badge = document.createElement('span');
                    badge.className = 'notification-badge';
                    notificationsLink.appendChild(badge);
                }

                badge.textContent = data.unread_count;

            } else if (badge) {
                badge.remove();
            }

        } catch (error) {
            console.error('Notifications update error:', error);
        }
    }


    // MESSAGES

    const messagesLink = document.querySelector(
        '.sidebar-link[data-messages-api]'
    );

    async function updateMessages() {

        if (!messagesLink) {
            return;
        }

        const apiUrl = messagesLink.dataset.messagesApi;

        try {
            const response = await fetch(apiUrl);

            if (!response.ok) {
                return;
            }

            const data = await response.json();

            let badge = messagesLink.querySelector(
                '.notification-badge'
            );

            if (data.unread_count > 0) {

                if (!badge) {
                    badge = document.createElement('span');
                    badge.className = 'notification-badge';
                    messagesLink.appendChild(badge);
                }

                badge.textContent = data.unread_count;

            } else if (badge) {
                badge.remove();
            }

        } catch (error) {
            console.error('Messages update error:', error);
        }
    }


    // INITIAL UPDATE

    updateNotifications();
    updateMessages();


    // UPDATE EVERY 5 SECONDS

    setInterval(function () {
        updateNotifications();
        updateMessages();
    }, 5000);

});