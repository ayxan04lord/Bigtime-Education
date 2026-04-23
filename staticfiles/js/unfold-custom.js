// Django Unfold Custom JavaScript for v0.76.0

document.addEventListener('DOMContentLoaded', function() {
    // Wait for Unfold to load completely
    setTimeout(() => {
        fixFieldVisibility();
        createThemeToggle();
        enhanceFormFields();
        setupSlugGeneration();
    }, 1000);
});

function fixFieldVisibility() {
    // Force all form fields to be visible
    const allInputs = document.querySelectorAll('input, textarea, select');
    allInputs.forEach(field => {
        field.style.display = 'block';
        field.style.visibility = 'visible';
        field.style.opacity = '1';
        
        // Remove any hidden classes
        field.classList.remove('hidden');
        
        // Ensure parent containers are visible
        let parent = field.parentElement;
        while (parent && parent !== document.body) {
            parent.style.display = 'block';
            parent.style.visibility = 'visible';
            parent.classList.remove('hidden');
            parent = parent.parentElement;
        }
    });
    
    // Force form rows to be visible
    const formRows = document.querySelectorAll('.form-row, .field-box, .fieldBox');
    formRows.forEach(row => {
        row.style.display = 'block';
        row.style.visibility = 'visible';
        row.style.opacity = '1';
        row.classList.remove('hidden');
    });
    
    // Force modules to be visible
    const modules = document.querySelectorAll('.module');
    modules.forEach(module => {
        module.style.display = 'block';
        module.style.visibility = 'visible';
        module.classList.remove('hidden');
    });
}

function createThemeToggle() {
    // Check if theme toggle already exists
    if (document.querySelector('.custom-theme-toggle-v76')) {
        return;
    }
    
    // Create theme toggle button
    const toggleButton = document.createElement('button');
    toggleButton.className = 'custom-theme-toggle-v76';
    toggleButton.innerHTML = '🌓';
    toggleButton.title = 'Toggle Dark/Light Mode';
    
    // Style the button for v0.76.0
    toggleButton.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 99999;
        background: #ffffff;
        border: 1px solid #d1d5db;
        border-radius: 50%;
        width: 48px;
        height: 48px;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        transition: all 0.3s ease;
        font-size: 20px;
    `;
    
    // Add click event
    toggleButton.addEventListener('click', function() {
        const html = document.documentElement;
        const currentTheme = html.getAttribute('data-theme') || 'light';
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
        
        // Set theme using data-theme attribute (v0.76.0 style)
        html.setAttribute('data-theme', newTheme);
        localStorage.setItem('unfold-theme-v76', newTheme);
        
        // Update button appearance
        updateToggleButton(toggleButton, newTheme);
        
        // Re-fix field visibility after theme change
        setTimeout(fixFieldVisibility, 100);
    });
    
    // Set initial theme
    const savedTheme = localStorage.getItem('unfold-theme-v76');
    const systemTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    const initialTheme = savedTheme || systemTheme;
    
    document.documentElement.setAttribute('data-theme', initialTheme);
    updateToggleButton(toggleButton, initialTheme);
    
    // Add to page
    document.body.appendChild(toggleButton);
}

function updateToggleButton(button, theme) {
    if (theme === 'dark') {
        button.innerHTML = '☀️';
        button.style.background = '#1f2937';
        button.style.borderColor = '#4b5563';
        button.style.color = '#ffffff';
        button.style.boxShadow = '0 4px 12px rgba(255, 255, 255, 0.1)';
    } else {
        button.innerHTML = '🌙';
        button.style.background = '#ffffff';
        button.style.borderColor = '#d1d5db';
        button.style.color = '#000000';
        button.style.boxShadow = '0 4px 12px rgba(0, 0, 0, 0.15)';
    }
}

function enhanceFormFields() {
    // Add focus/blur effects to form fields
    const formFields = document.querySelectorAll('input, textarea, select');
    
    formFields.forEach(field => {
        field.addEventListener('focus', function() {
            this.parentElement.classList.add('field-focused');
        });
        
        field.addEventListener('blur', function() {
            this.parentElement.classList.remove('field-focused');
        });
    });
}

function setupSlugGeneration() {
    // Auto-generate slug from title fields
    const titleFields = document.querySelectorAll('input[name*="title"], input[name*="name"]');
    const slugFields = document.querySelectorAll('input[name*="slug"]');
    
    if (titleFields.length > 0 && slugFields.length > 0) {
        titleFields.forEach((titleField, index) => {
            if (slugFields[index]) {
                titleField.addEventListener('input', function() {
                    const slug = generateSlug(this.value);
                    slugFields[index].value = slug;
                });
            }
        });
    }
}

function generateSlug(text) {
    return text
        .toLowerCase()
        .trim()
        // Replace Azerbaijani characters
        .replace(/ə/g, 'e')
        .replace(/ı/g, 'i')
        .replace(/ö/g, 'o')
        .replace(/ü/g, 'u')
        .replace(/ç/g, 'c')
        .replace(/ş/g, 's')
        .replace(/ğ/g, 'g')
        // Replace spaces and special characters with hyphens
        .replace(/[^a-z0-9]+/g, '-')
        // Remove leading/trailing hyphens
        .replace(/^-+|-+$/g, '');
}

// Listen for system theme changes
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function(e) {
    if (!localStorage.getItem('unfold-theme-v76')) {
        const newTheme = e.matches ? 'dark' : 'light';
        document.documentElement.setAttribute('data-theme', newTheme);
        
        const toggleButton = document.querySelector('.custom-theme-toggle-v76');
        if (toggleButton) {
            updateToggleButton(toggleButton, newTheme);
        }
        
        // Re-fix field visibility after theme change
        setTimeout(fixFieldVisibility, 100);
    }
});

// Periodically check and fix field visibility
setInterval(fixFieldVisibility, 2000);

// Add custom styles for better integration with v0.76.0
const style = document.createElement('style');
style.textContent = `
    .field-focused {
        transform: translateY(-1px);
        transition: transform 0.2s ease-in-out;
    }
    
    .form-row {
        margin-bottom: 1rem;
        transition: all 0.2s ease-in-out;
        display: block !important;
        visibility: visible !important;
    }
    
    .form-row:hover {
        background-color: rgba(168, 85, 247, 0.02);
        border-radius: 6px;
        padding: 4px;
        margin: -4px;
        margin-bottom: calc(1rem - 8px);
    }
    
    [data-theme="dark"] .form-row:hover {
        background-color: rgba(168, 85, 247, 0.05);
    }
    
    .custom-theme-toggle-v76:hover {
        transform: scale(1.1);
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.2);
    }
    
    [data-theme="dark"] .custom-theme-toggle-v76:hover {
        box-shadow: 0 6px 16px rgba(255, 255, 255, 0.15);
    }
    
    /* Force visibility for all form elements */
    input, textarea, select, .form-row, .field-box, .module {
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
    }
`;
document.head.appendChild(style);

// Enhanced Collapsible Navigation for Unfold 0.76.0
function initializeCollapsibleNavigation() {
    // Wait for the sidebar to be rendered
    setTimeout(() => {
        setupCollapsibleGroups();
        restoreNavigationState();
        highlightActiveNavigation();
    }, 500);
}

function setupCollapsibleGroups() {
    // Find all navigation groups with collapsible property
    const navigationGroups = document.querySelectorAll('[data-collapsible="true"]');
    
    navigationGroups.forEach((group, index) => {
        const title = group.querySelector('.navigation-group-title');
        const items = group.querySelector('.navigation-items');
        
        if (title && items) {
            // Add unique identifier
            group.setAttribute('data-group-id', `nav-group-${index}`);
            
            // Add click handler to title
            title.addEventListener('click', function(e) {
                e.preventDefault();
                toggleNavigationGroup(group);
            });
            
            // Add keyboard support
            title.addEventListener('keydown', function(e) {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    toggleNavigationGroup(group);
                }
            });
            
            // Make title focusable
            title.setAttribute('tabindex', '0');
            title.setAttribute('role', 'button');
            title.setAttribute('aria-expanded', 'true');
        }
    });
}

function toggleNavigationGroup(group) {
    const isCollapsed = group.classList.contains('collapsed');
    const title = group.querySelector('.navigation-group-title');
    const items = group.querySelector('.navigation-items');
    const groupId = group.getAttribute('data-group-id');
    
    if (isCollapsed) {
        // Expand
        group.classList.remove('collapsed');
        title.setAttribute('aria-expanded', 'true');
        items.style.maxHeight = items.scrollHeight + 'px';
        items.style.opacity = '1';
        
        // Save state
        localStorage.setItem(`unfold-nav-${groupId}`, 'expanded');
    } else {
        // Collapse
        group.classList.add('collapsed');
        title.setAttribute('aria-expanded', 'false');
        items.style.maxHeight = '0';
        items.style.opacity = '0';
        
        // Save state
        localStorage.setItem(`unfold-nav-${groupId}`, 'collapsed');
    }
    
    // Animate the transition
    setTimeout(() => {
        if (!isCollapsed) {
            items.style.maxHeight = '0';
        } else {
            items.style.maxHeight = 'none';
        }
    }, 300);
}

function restoreNavigationState() {
    const navigationGroups = document.querySelectorAll('[data-group-id]');
    
    navigationGroups.forEach(group => {
        const groupId = group.getAttribute('data-group-id');
        const savedState = localStorage.getItem(`unfold-nav-${groupId}`);
        
        if (savedState === 'collapsed') {
            group.classList.add('collapsed');
            const title = group.querySelector('.navigation-group-title');
            const items = group.querySelector('.navigation-items');
            
            if (title && items) {
                title.setAttribute('aria-expanded', 'false');
                items.style.maxHeight = '0';
                items.style.opacity = '0';
            }
        }
    });
}

function highlightActiveNavigation() {
    const currentPath = window.location.pathname;
    const navigationItems = document.querySelectorAll('.navigation-item');
    
    navigationItems.forEach(item => {
        const link = item.getAttribute('href');
        if (link && currentPath.includes(link)) {
            item.classList.add('active');
            
            // Ensure parent group is expanded
            const parentGroup = item.closest('[data-collapsible="true"]');
            if (parentGroup && parentGroup.classList.contains('collapsed')) {
                toggleNavigationGroup(parentGroup);
            }
        }
    });
}

// Enhanced search functionality for navigation
function initializeNavigationSearch() {
    const searchInput = document.querySelector('.sidebar-search input');
    if (!searchInput) return;
    
    searchInput.addEventListener('input', function() {
        const searchTerm = this.value.toLowerCase().trim();
        filterNavigationItems(searchTerm);
    });
}

function filterNavigationItems(searchTerm) {
    const navigationItems = document.querySelectorAll('.navigation-item');
    const navigationGroups = document.querySelectorAll('[data-collapsible="true"]');
    
    if (!searchTerm) {
        // Show all items and restore group states
        navigationItems.forEach(item => {
            item.style.display = 'flex';
        });
        navigationGroups.forEach(group => {
            group.style.display = 'block';
        });
        restoreNavigationState();
        return;
    }
    
    // Hide all groups initially
    navigationGroups.forEach(group => {
        group.style.display = 'none';
    });
    
    // Show matching items and their groups
    navigationItems.forEach(item => {
        const text = item.textContent.toLowerCase();
        const matches = text.includes(searchTerm);
        
        if (matches) {
            item.style.display = 'flex';
            
            // Show parent group and expand it
            const parentGroup = item.closest('[data-collapsible="true"]');
            if (parentGroup) {
                parentGroup.style.display = 'block';
                parentGroup.classList.remove('collapsed');
                
                const items = parentGroup.querySelector('.navigation-items');
                const title = parentGroup.querySelector('.navigation-group-title');
                
                if (items && title) {
                    items.style.maxHeight = 'none';
                    items.style.opacity = '1';
                    title.setAttribute('aria-expanded', 'true');
                }
            }
        } else {
            item.style.display = 'none';
        }
    });
}

// Smooth scrolling for navigation
function initializeSmoothScrolling() {
    const navigationItems = document.querySelectorAll('.navigation-item');
    
    navigationItems.forEach(item => {
        item.addEventListener('click', function(e) {
            // Add loading state
            this.classList.add('loading');
            
            // Remove loading state after navigation
            setTimeout(() => {
                this.classList.remove('loading');
            }, 1000);
        });
    });
}

// Keyboard navigation support
function initializeKeyboardNavigation() {
    const navigationItems = document.querySelectorAll('.navigation-item, .navigation-group-title');
    
    navigationItems.forEach((item, index) => {
        item.addEventListener('keydown', function(e) {
            switch(e.key) {
                case 'ArrowDown':
                    e.preventDefault();
                    focusNextItem(navigationItems, index);
                    break;
                case 'ArrowUp':
                    e.preventDefault();
                    focusPreviousItem(navigationItems, index);
                    break;
                case 'Home':
                    e.preventDefault();
                    navigationItems[0].focus();
                    break;
                case 'End':
                    e.preventDefault();
                    navigationItems[navigationItems.length - 1].focus();
                    break;
            }
        });
    });
}

function focusNextItem(items, currentIndex) {
    const nextIndex = (currentIndex + 1) % items.length;
    items[nextIndex].focus();
}

function focusPreviousItem(items, currentIndex) {
    const prevIndex = currentIndex === 0 ? items.length - 1 : currentIndex - 1;
    items[prevIndex].focus();
}

// Initialize all navigation enhancements
document.addEventListener('DOMContentLoaded', function() {
    setTimeout(() => {
        initializeCollapsibleNavigation();
        initializeNavigationSearch();
        initializeSmoothScrolling();
        initializeKeyboardNavigation();
    }, 1500);
});

// Re-initialize after AJAX requests (for dynamic content)
document.addEventListener('unfold:content-loaded', function() {
    setTimeout(() => {
        initializeCollapsibleNavigation();
        highlightActiveNavigation();
    }, 100);
});

// Add CSS for enhanced navigation animations
const navigationStyles = document.createElement('style');
navigationStyles.textContent = `
    /* Enhanced navigation animations */
    .navigation-items {
        transition: max-height 0.3s ease-in-out, opacity 0.3s ease-in-out !important;
        overflow: hidden !important;
    }
    
    .navigation-group-title {
        transition: all 0.2s ease-in-out !important;
        user-select: none !important;
    }
    
    .navigation-group-title::after {
        transition: transform 0.2s ease-in-out !important;
    }
    
    .navigation-item {
        transition: all 0.2s ease-in-out !important;
    }
    
    .navigation-item.loading {
        opacity: 0.6 !important;
        transform: translateX(4px) !important;
    }
    
    .navigation-item.active {
        position: relative !important;
    }
    
    .navigation-item.active::before {
        content: "" !important;
        position: absolute !important;
        left: -4px !important;
        top: 0 !important;
        bottom: 0 !important;
        width: 3px !important;
        background-color: #a855f7 !important;
        border-radius: 0 2px 2px 0 !important;
    }
    
    /* Focus styles for accessibility */
    .navigation-group-title:focus,
    .navigation-item:focus {
        outline: 2px solid #a855f7 !important;
        outline-offset: 2px !important;
        border-radius: 4px !important;
    }
    
    /* Search highlighting */
    .navigation-item.search-highlight {
        background-color: rgba(168, 85, 247, 0.1) !important;
        border-left: 3px solid #a855f7 !important;
        padding-left: 9px !important;
    }
    
    [data-theme="dark"] .navigation-item.search-highlight {
        background-color: rgba(168, 85, 247, 0.2) !important;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .navigation-group-title {
            padding: 8px 12px !important;
            font-size: 0.8rem !important;
        }
        
        .navigation-item {
            padding: 6px 10px !important;
            font-size: 0.8rem !important;
        }
    }
`;
document.head.appendChild(navigationStyles);