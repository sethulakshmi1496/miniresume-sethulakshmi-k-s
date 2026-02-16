document.addEventListener('DOMContentLoaded', () => {
    const resumeForm = document.getElementById('resumeForm');
    const fileInput = document.getElementById('resume_file');
    const fileName = document.querySelector('.file-name');

    // File upload display
    if (fileInput) {
        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length > 0) {
                fileName.textContent = e.target.files[0].name;
            } else {
                fileName.textContent = 'No file chosen';
            }
        });
    }

    // Resume form submission
    if (resumeForm) {
        resumeForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            if (!resumeForm.checkValidity()) {
                resumeForm.reportValidity();
                return;
            }

            const formData = new FormData(resumeForm);

            // Get CSRF token
            const csrftoken = getCookie('csrftoken');

            try {
                const response = await fetch('/api/resumes', {
                    method: 'POST',
                    headers: {
                        'X-CSRFToken': csrftoken
                    },
                    body: formData
                });

                const data = await response.json();

                if (response.ok) {
                    showPopup('✅ Resume submitted successfully!', 'success');
                    resumeForm.reset();
                    fileName.textContent = 'No file chosen';
                } else {
                    let errorMsg = 'Failed to submit resume';
                    if (data.detail) {
                        errorMsg = data.detail;
                    } else if (typeof data === 'object') {
                        // Handle field-specific errors
                        const errors = [];
                        for (const [field, messages] of Object.entries(data)) {
                            if (Array.isArray(messages)) {
                                errors.push(`${field}: ${messages.join(', ')}`);
                            }
                        }
                        if (errors.length > 0) {
                            errorMsg = errors.join('; ');
                        }
                    }
                    showPopup(`❌ Error: ${errorMsg}`, 'error');
                }
            } catch (error) {
                showPopup(`❌ Network error: ${error.message}`, 'error');
            }
        });
    }
});

// Admin Modal Functions
function showAdminLogin() {
    document.getElementById('adminModal').style.display = 'block';
}

function closeAdminLogin() {
    document.getElementById('adminModal').style.display = 'none';
}

// Close modal when clicking outside
window.onclick = function (event) {
    const modal = document.getElementById('adminModal');
    if (event.target === modal) {
        modal.style.display = 'none';
    }
}

// Popup notification
function showPopup(message, type) {
    const popup = document.getElementById('messagePopup');
    const popupContent = popup.querySelector('.popup-content');
    const popupMessage = popup.querySelector('.popup-message');
    const popupIcon = popup.querySelector('.popup-icon');

    popupMessage.textContent = message;
    popupContent.className = `popup-content ${type}`;

    if (type === 'success') {
        popupIcon.textContent = '✓';
    } else {
        popupIcon.textContent = '✕';
    }

    popup.classList.remove('hidden');

    setTimeout(() => {
        popup.classList.add('hidden');
    }, 5000);
}

// Get CSRF token from cookie
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
