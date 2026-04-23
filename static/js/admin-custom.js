// Custom Admin JavaScript
document.addEventListener('DOMContentLoaded', function() {
    // Theme toggle functionality
    function createThemeToggle() {
        const toggle = document.createElement('button');
        toggle.className = 'theme-toggle';
        toggle.innerHTML = '🌙';
        toggle.title = 'Toggle Theme';
        
        // Get current theme
        const currentTheme = localStorage.getItem('theme') || 'auto';
        updateThemeIcon(toggle, currentTheme);
        
        toggle.addEventListener('click', function() {
            const themes = ['light', 'dark', 'auto'];
            const currentIndex = themes.indexOf(currentTheme);
            const nextTheme = themes[(currentIndex + 1) % themes.length];
            
            localStorage.setItem('theme', nextTheme);
            document.documentElement.setAttribute('data-theme', nextTheme);
            updateThemeIcon(toggle, nextTheme);
            
            // Trigger theme change event
            window.dispatchEvent(new CustomEvent('themechange', { detail: nextTheme }));
        });
        
        document.body.appendChild(toggle);
    }
    
    function updateThemeIcon(toggle, theme) {
        const icons = {
            'light': '☀️',
            'dark': '🌙',
            'auto': '🌓'
        };
        toggle.innerHTML = icons[theme] || '🌓';
    }
    
    // Apply saved theme
    function applyTheme() {
        const savedTheme = localStorage.getItem('theme') || 'auto';
        document.documentElement.setAttribute('data-theme', savedTheme);
        
        if (savedTheme === 'auto') {
            const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
            document.documentElement.setAttribute('data-theme', prefersDark ? 'dark' : 'light');
        }
    }
    
    // Initialize
    applyTheme();
    createThemeToggle();
    
    // Listen for system theme changes
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function(e) {
        if (localStorage.getItem('theme') === 'auto') {
            document.documentElement.setAttribute('data-theme', e.matches ? 'dark' : 'light');
        }
    });
});