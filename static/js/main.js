document.addEventListener('DOMContentLoaded', () => {
    const passwordInput = document.getElementById('password-input');
    const toggleBtn = document.getElementById('toggle-visibility');
    const iconEye = document.getElementById('icon-eye');
    const iconEyeOff = document.getElementById('icon-eye-off');
    
    const strengthBar = document.getElementById('strength-bar');
    const strengthCategory = document.getElementById('strength-category');
    const scoreValue = document.getElementById('score-value');
    
    const reqLength = document.getElementById('req-length');
    const reqUpper = document.getElementById('req-uppercase');
    const reqLower = document.getElementById('req-lowercase');
    const reqNumber = document.getElementById('req-number');
    const reqSpecial = document.getElementById('req-special');
    
    const feedbackList = document.getElementById('feedback-list');
    
    const generateBtn = document.getElementById('generate-btn');
    const saveBtn = document.getElementById('save-btn');
    const toastMessage = document.getElementById('toast-message');
    
    // Debounce function to prevent API spam
    function debounce(func, wait) {
        let timeout;
        return function(...args) {
            clearTimeout(timeout);
            timeout = setTimeout(() => func.apply(this, args), wait);
        };
    }
    
    // Toggle Password Visibility
    toggleBtn.addEventListener('click', () => {
        if (passwordInput.type === 'password') {
            passwordInput.type = 'text';
            iconEye.style.display = 'none';
            iconEyeOff.style.display = 'block';
        } else {
            passwordInput.type = 'password';
            iconEye.style.display = 'block';
            iconEyeOff.style.display = 'none';
        }
    });
    
    // Analyze Password
    const analyzePassword = async (password) => {
        if (!password) {
            resetUI();
            return;
        }
        
        try {
            const response = await fetch('/api/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ password })
            });
            
            const data = await response.json();
            updateUI(data);
        } catch (error) {
            console.error('Error analyzing password:', error);
        }
    };
    
    const debouncedAnalyze = debounce((e) => analyzePassword(e.target.value), 300);
    passwordInput.addEventListener('input', debouncedAnalyze);
    
    // Reset UI when empty
    function resetUI() {
        strengthBar.style.width = '0%';
        strengthBar.style.backgroundColor = 'var(--text-secondary)';
        strengthCategory.textContent = 'None';
        strengthCategory.style.color = 'var(--text-secondary)';
        scoreValue.textContent = '0';
        
        // Reset criteria
        const criteria = [reqLength, reqUpper, reqLower, reqNumber, reqSpecial];
        criteria.forEach(el => el.classList.remove('met'));
        
        feedbackList.innerHTML = '<p class="placeholder-text">Start typing to see analysis...</p>';
        saveBtn.disabled = true;
    }
    
    // Update UI based on API response
    function updateUI(data) {
        // Update score & bar
        scoreValue.textContent = Math.round(data.score);
        strengthBar.style.width = `${data.score}%`;
        
        // Update category & color
        let colorVar = '--text-secondary';
        if (data.category === 'Weak') colorVar = '--strength-1';
        else if (data.category === 'Medium') colorVar = '--strength-2';
        else if (data.category === 'Strong') colorVar = '--strength-3';
        else if (data.category === 'Very Strong') colorVar = '--strength-4';
        
        if (data.score === 0 && data.category === 'Weak') colorVar = '--strength-0';
        
        strengthBar.style.backgroundColor = `var(${colorVar})`;
        strengthCategory.textContent = data.category;
        strengthCategory.style.color = `var(${colorVar})`;
        
        // Update criteria checklist
        data.criteria.length ? reqLength.classList.add('met') : reqLength.classList.remove('met');
        data.criteria.uppercase ? reqUpper.classList.add('met') : reqUpper.classList.remove('met');
        data.criteria.lowercase ? reqLower.classList.add('met') : reqLower.classList.remove('met');
        data.criteria.numbers ? reqNumber.classList.add('met') : reqNumber.classList.remove('met');
        data.criteria.special ? reqSpecial.classList.add('met') : reqSpecial.classList.remove('met');
        
        // Update feedback
        feedbackList.innerHTML = '';
        if (data.feedback && data.feedback.length > 0) {
            data.feedback.forEach(item => {
                const p = document.createElement('p');
                p.className = 'feedback-item';
                if (item.includes('Warning') || item.includes('used before')) {
                    p.classList.add('warning');
                }
                p.textContent = item;
                feedbackList.appendChild(p);
            });
        } else {
            feedbackList.innerHTML = '<p class="placeholder-text" style="color: var(--accent);">Your password looks great! No suggestions.</p>';
        }
        
        // Enable/Disable Save button
        if (data.score >= 40 && !data.in_history) {
            saveBtn.disabled = false;
        } else {
            saveBtn.disabled = true;
        }
    }
    
    // Generate Password
    generateBtn.addEventListener('click', async () => {
        try {
            const response = await fetch('/api/generate');
            const data = await response.json();
            
            // Set input value
            passwordInput.value = data.password;
            
            // Trigger analysis
            analyzePassword(data.password);
            
            // Make visible temporarily to show the generated password
            if (passwordInput.type === 'password') {
                toggleBtn.click();
            }
            
            showToast('Strong password generated!', 'success');
        } catch (error) {
            console.error('Error generating password:', error);
            showToast('Failed to generate password', 'error');
        }
    });
    
    // Save Password (Test History)
    saveBtn.addEventListener('click', async () => {
        const password = passwordInput.value;
        if (!password) return;
        
        try {
            const response = await fetch('/api/save', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ password })
            });
            
            const data = await response.json();
            
            if (data.success) {
                showToast(data.message, 'success');
                // Re-analyze to show it's now in history
                analyzePassword(password);
            } else {
                showToast(data.message, 'error');
            }
        } catch (error) {
            console.error('Error saving password:', error);
            showToast('Failed to connect to server', 'error');
        }
    });
    
    // Toast Notification
    function showToast(message, type) {
        toastMessage.textContent = message;
        toastMessage.className = `toast show ${type}`;
        
        setTimeout(() => {
            toastMessage.classList.remove('show');
        }, 3000);
    }
});
