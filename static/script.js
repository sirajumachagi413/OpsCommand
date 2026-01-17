document.addEventListener('DOMContentLoaded', () => {
    const resolveButtons = document.querySelectorAll('.btn-resolve');

    resolveButtons.forEach(button => {
        button.addEventListener('click', function () {
            const id = this.getAttribute('data-id');
            resolveTicket(id);
        });
    });
});

function resolveTicket(id) {
    if (!confirm("Are you sure you want to mark this ticket as Resolved?")) return;

    fetch(`/resolve/${id}`, {
        method: 'POST'
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Locate the row and update it visually without reload
                const row = document.querySelector(`tr[data-id="${id}"]`);
                if (row) {
                    // Find the actions cell and replace the button
                    const btn = row.querySelector('.btn-resolve');
                    if (btn) {
                        // Create the checkmark span
                        const check = document.createElement('span');
                        check.className = 'resolved-check';
                        check.textContent = '✓';
                        btn.parentNode.replaceChild(check, btn);
                    }

                    // Update text
                    const statusSpan = row.querySelector('.status');
                    if (statusSpan) {
                        statusSpan.textContent = 'Resolved';
                        statusSpan.className = 'status status-resolved';
                    }
                }
            }
        })
        .catch(error => console.error('Error:', error));
}
