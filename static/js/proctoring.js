/**
 * QuizTech Proctoring System
 * Monitors student behavior during quiz attempts
 */

class ProctoringMonitor {
    constructor(attemptId) {
        this.attemptId = attemptId;
        this.violationCount = 0;
        this.isTabVisible = true;
        this.windowFocused = true;
        this.lastActiveTime = Date.now();
        this.MAX_VIOLATIONS = 2; // Auto-submit after 2nd tab switch
        
        if (!this.attemptId) {
            console.error('Proctoring Monitor Error: No attempt ID provided');
            return;
        }
        
        this.init();
    }
    
    init() {
        // Tab visibility monitoring
        document.addEventListener('visibilitychange', () => this.handleTabSwitch());
        
        // Window focus monitoring  
        window.addEventListener('blur', () => this.handleWindowBlur());
        window.addEventListener('focus', () => this.handleWindowFocus());
        
        // Fullscreen monitoring (if required)
        document.addEventListener('fullscreenchange', () => this.handleFullscreenChange());
        document.addEventListener('webkitfullscreenchange', () => this.handleFullscreenChange());
        document.addEventListener('mozfullscreenchange', () => this.handleFullscreenChange());
        document.addEventListener('msfullscreenchange', () => this.handleFullscreenChange());
        
        // Right-click disabled
        document.addEventListener('contextmenu', (e) => this.handleContextMenu(e));
        
        // Keyboard shortcuts disabled
        document.addEventListener('keydown', (e) => this.handleKeyDown(e));
        
        // Console warning
        console.log('%cQuizTech Proctoring System Active', 'color: #3b82f6; font-size: 14px; font-weight: bold;');
        console.log('%cThis quiz is being proctored. Suspicious activity will be recorded.', 'color: #ef4444; font-size: 12px;');
    }
    
    /**
     * Handle tab/window visibility changes
     */
    handleTabSwitch() {
        this.isTabVisible = !document.hidden;
        
        if (!this.isTabVisible) {
            // User switched tabs
            this.violationCount++;
            this.logViolation('tab_switch', 'Student switched to a different tab during quiz');
            
            if (this.violationCount === 1) {
                this.showWarning('⚠️ FIRST WARNING: Tab Switch Detected', 'Switching tabs is not allowed! One more violation and your quiz will be auto-cancelled.');
            } else if (this.violationCount >= this.MAX_VIOLATIONS) {
                this.showFatalWarning('⛔ QUIZ CANCELLED', 'Maximum tab switches exceeded. Your quiz has been cancelled and marks set to ZERO.');
            }
        } else {
            // User came back
            this.showNotification('👁️ Welcome Back', `Warning! Violation count: ${this.violationCount}/${this.MAX_VIOLATIONS}. One more tab switch will cancel your quiz.`);
        }
    }
    
    /**
     * Handle window blur
     */
    handleWindowBlur() {
        this.windowFocused = false;
        this.violationCount++;
        this.logViolation('window_blur', 'Student lost focus on quiz window');
        this.showWarning('⚠️ Window Lost Focus', 'Please keep the quiz window focused.');
    }
    
    /**
     * Handle window focus
     */
    handleWindowFocus() {
        this.windowFocused = true;
    }
    
    /**
     * Handle fullscreen state change
     */
    handleFullscreenChange() {
        if (!document.fullscreenElement && !document.webkitFullscreenElement) {
            // Exited fullscreen
            this.violationCount++;
            this.logViolation('full_screen', 'Student exited fullscreen mode during quiz');
            this.showWarning('⚠️ Fullscreen Exited', 'Please stay in fullscreen during the quiz.');
        }
    }
    
    /**
     * Disable right-click context menu
     */
    handleContextMenu(e) {
        e.preventDefault();
        this.logViolation('unusual_activity', 'Right-click context menu attempted');
        return false;
    }
    
    /**
     * Handle keyboard shortcuts
     */
    handleKeyDown(e) {
        // Disable dev tools (F12, Ctrl+Shift+I, Ctrl+Shift+C, Ctrl+Shift+J)
        const developerKeys = [
            (e.key === 'F12'),
            (e.ctrlKey && e.shiftKey && e.key === 'I'),
            (e.ctrlKey && e.shiftKey && e.key === 'C'),
            (e.ctrlKey && e.shiftKey && e.key === 'J'),
            (e.ctrlKey && e.key === 'Home'),
        ];
        
        if (developerKeys.some(key => key)) {
            e.preventDefault();
            this.logViolation('unusual_activity', 'Developer tools access attempted');
            this.showWarning('⚠️ Development Tools', 'Development tools are disabled during quiz.');
            return false;
        }
    }
    
    /**
     * Log violation to server
     */
    async logViolation(violationType, description) {
        if (!this.attemptId) {
            console.error('Cannot log violation: No attempt ID');
            return;
        }
        
        try {
            const response = await fetch('/proctoring/log-violation/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCsrfToken()
                },
                body: JSON.stringify({
                    attempt_id: this.attemptId,
                    violation_type: violationType,
                    description: description
                })
            });
            
            const data = await response.json();
            
            if (data.success) {
                this.violationCount = data.violation_count;
                console.log(`Violation logged: ${violationType} (Count: ${this.violationCount}/${this.MAX_VIOLATIONS})`);
                
                if (data.auto_submitted) {
                    this.showFatalWarning('⛔ QUIZ CANCELLED', 
                        'Too many violations detected. Your quiz has been cancelled and all marks set to ZERO. You will be redirected...');
                    setTimeout(() => {
                        window.location.href = `/attempt/${this.attemptId}/results/`;
                    }, 4000);
                }
            }
        } catch (error) {
            console.error('Error logging violation:', error);
        }
    }
    
    /**
     * Show warning notification
     */
    showWarning(title, message) {
        const warning = document.createElement('div');
        warning.className = 'fixed top-4 right-4 glass rounded-lg p-4 border border-orange-500/50 bg-orange-500/10 z-50 max-w-md animate-slide-in';
        warning.innerHTML = `
            <p class="font-semibold text-orange-400">${title}</p>
            <p class="text-sm text-orange-300 mt-1">${message}</p>
            <p class="text-xs text-orange-300 mt-2">Violations: <strong>${this.violationCount}/3</strong></p>
        `;
        
        document.body.appendChild(warning);
        
        setTimeout(() => {
            warning.style.animation = 'slideOut 0.3s ease-out forwards';
            setTimeout(() => warning.remove(), 300);
        }, 4000);
    }
    
    /**
     * Show fatal warning (auto-submit)
     */
    showFatalWarning(title, message) {
        const warning = document.createElement('div');
        warning.className = 'fixed inset-0 bg-black/80 flex items-center justify-center z-50';
        warning.innerHTML = `
            <div class="glass rounded-xl p-8 border border-red-500/50 bg-red-500/10 text-center max-w-md mx-4">
                <p class="text-4xl mb-4">⛔</p>
                <p class="font-semibold text-red-400 text-xl">${title}</p>
                <p class="text-red-300 mt-2">${message}</p>
                <p class="text-sm text-red-300 mt-4">Redirecting...</p>
            </div>
        `;
        
        document.body.appendChild(warning);
    }
    
    /**
     * Show notification
     */
    showNotification(title, message) {
        const notification = document.createElement('div');
        notification.className = 'fixed top-4 right-4 glass rounded-lg p-4 border border-blue-500/50 bg-blue-500/10 z-50 max-w-md animate-slide-in';
        notification.innerHTML = `
            <p class="font-semibold text-blue-400">${title}</p>
            <p class="text-sm text-blue-300 mt-1">${message}</p>
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.animation = 'slideOut 0.3s ease-out forwards';
            setTimeout(() => notification.remove(), 300);
        }, 3000);
    }
    
    /**
     * Get CSRF token from cookie or meta tag
     */
    getCsrfToken() {
        return document.querySelector('[name=csrfmiddlewaretoken]')?.value ||
               document.querySelector('meta[name="csrf-token"]')?.content ||
               this.getCSRFFromCookie();
    }
    
    /**
     * Get CSRF token from cookies
     */
    getCSRFFromCookie() {
        const name = 'csrftoken';
        let cookieValue = null;
        
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let cookie of cookies) {
                cookie = cookie.trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        
        return cookieValue;
    }
}

// Initialize proctoring when page loads
function initializePracting(attemptId) {
    console.log('Initializing Proctoring Monitor with attemptId:', attemptId);
    if (attemptId && attemptId !== '') {
        window.proctoringMonitor = new ProctoringMonitor(attemptId);
        console.log('✅ Proctoring Monitor Initialized Successfully');
    } else {
        console.error('❌ Cannot initialize proctoring: Invalid or missing attemptId');
    }
}

// Add slide-in animation
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateX(100%);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes slideOut {
        from {
            opacity: 1;
            transform: translateX(0);
        }
        to {
            opacity: 0;
            transform: translateX(100%);
        }
    }
    
    .animate-slide-in {
        animation: slideIn 0.3s ease-out;
    }
`;
document.head.appendChild(style);

// Export for use
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { ProctoringMonitor, initializePracting };
}
