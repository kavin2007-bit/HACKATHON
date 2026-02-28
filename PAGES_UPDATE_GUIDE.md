# Frontend Pages Update Guide

## Quick Reference for Updating Remaining Pages

This guide provides a template and steps for updating the remaining 5+ HTML pages to use the modern design system.

## Pages to Update

- [ ] `concept.html` - Concept Coach
- [ ] `planner.html` - Study Planner  
- [ ] `integrity.html` - Integrity Check
- [ ] `mastery.html` - Mastery Tracking
- [ ] `translator.html` - Multi-Language Translator
- [ ] `video.html` - Video Learning

## Template Structure

### 1. HTML Head Section

Replace or update the `<head>` with this template:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="[PAGE DESCRIPTION]">
    <meta name="theme-color" content="#6366f1">
    <title>[PAGE TITLE]</title>
    <style>
        /* Inline CSS with modern variables and design system */
        :root {
            --primary: #6366f1;
            --primary-dark: #4f46e5;
            --secondary: #ec4899;
            --success: #10b981;
            --warning: #f59e0b;
            --danger: #ef4444;
            --gray-50: #f9fafb;
            --gray-100: #f3f4f6;
            --gray-200: #e5e7eb;
            --gray-300: #d1d5db;
            --gray-600: #4b5563;
            --gray-700: #374151;
            --gray-900: #111827;
            --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
            --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
            --radius-md: 8px;
            --radius-lg: 12px;
            --radius-xl: 16px;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            min-height: 100vh;
            color: var(--gray-900);
            line-height: 1.6;
        }

        /* Navigation Bar */
        nav {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            padding: 1rem 2rem;
            box-shadow: var(--shadow-md);
            position: sticky;
            top: 0;
            z-index: 100;
        }

        nav .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        nav .logo {
            font-size: 1.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            text-decoration: none;
        }

        nav .nav-links {
            display: flex;
            gap: 2rem;
            list-style: none;
        }

        nav a {
            color: var(--gray-700);
            text-decoration: none;
            font-weight: 500;
            transition: color 0.3s ease;
        }

        nav a:hover,
        nav a.active {
            color: var(--primary);
        }

        @media (max-width: 768px) {
            nav .nav-links {
                display: none;
            }
        }

        /* Main Container */
        .main-container {
            max-width: 1000px;
            margin: 2rem auto;
            padding: 0 1rem;
            flex: 1;
        }

        /* Page Header */
        .page-header {
            background: white;
            border-radius: var(--radius-lg);
            padding: 2rem;
            margin-bottom: 2rem;
            box-shadow: var(--shadow-md);
            animation: fadeInDown 0.5s ease;
        }

        .page-header h1 {
            font-size: 2rem;
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }

        .page-header p {
            color: var(--gray-600);
            font-size: 1.1rem;
        }

        /* Cards */
        .card {
            background: white;
            border-radius: var(--radius-lg);
            padding: 1.5rem;
            box-shadow: var(--shadow-md);
            transition: all 0.3s ease;
            animation: fadeInUp 0.5s ease;
        }

        .card:hover {
            box-shadow: var(--shadow-lg);
            transform: translateY(-2px);
        }

        .card-header {
            border-bottom: 2px solid var(--gray-100);
            padding-bottom: 1rem;
            margin-bottom: 1rem;
            font-weight: 600;
            color: var(--gray-900);
        }

        .card-body {
            flex: 1;
        }

        .card-footer {
            border-top: 2px solid var(--gray-100);
            padding-top: 1rem;
            margin-top: 1rem;
            display: flex;
            gap: 1rem;
        }

        /* Buttons */
        .btn {
            padding: 0.75rem 1.5rem;
            border: none;
            border-radius: var(--radius-md);
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 1rem;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
        }

        .btn-primary {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
            color: white;
        }

        .btn-primary:hover {
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
            transform: translateY(-2px);
        }

        .btn-secondary {
            background: var(--gray-100);
            color: var(--gray-900);
        }

        .btn-secondary:hover {
            background: var(--gray-200);
        }

        .btn-success {
            background: var(--success);
            color: white;
        }

        .btn-danger {
            background: var(--danger);
            color: white;
        }

        .btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }

        /* Forms */
        .form-group {
            margin-bottom: 1.5rem;
        }

        .form-group label {
            display: block;
            font-weight: 600;
            margin-bottom: 0.5rem;
            color: var(--gray-900);
        }

        .form-control {
            width: 100%;
            padding: 0.75rem 1rem;
            border: 2px solid var(--gray-200);
            border-radius: var(--radius-md);
            font-size: 1rem;
            font-family: inherit;
            transition: all 0.3s ease;
        }

        .form-control:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
        }

        /* Alerts */
        .alert {
            padding: 1rem;
            border-radius: var(--radius-md);
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.75rem;
            border-left: 4px solid;
        }

        .alert-info {
            background: rgba(59, 130, 246, 0.1);
            color: #1e3a8a;
            border-left-color: #3b82f6;
        }

        .alert-success {
            background: rgba(16, 185, 129, 0.1);
            color: #065f46;
            border-left-color: #10b981;
        }

        .alert-warning {
            background: rgba(245, 158, 11, 0.1);
            color: #78350f;
            border-left-color: #f59e0b;
        }

        .alert-danger {
            background: rgba(239, 68, 68, 0.1);
            color: #7f1d1d;
            border-left-color: #ef4444;
        }

        /* Animations */
        @keyframes fadeInDown {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        .animate-fadeInDown { animation: fadeInDown 0.5s ease; }
        .animate-fadeInUp { animation: fadeInUp 0.5s ease; }
        .animate-fadeIn { animation: fadeIn 0.3s ease; }
        .animate-pulse { animation: pulse 2s infinite; }

        /* Utilities */
        .text-center { text-align: center; }
        .text-muted { color: var(--gray-600); }
        .font-bold { font-weight: 700; }
        .mt-2 { margin-top: 0.5rem; }
        .mb-2 { margin-bottom: 0.5rem; }
        .p-4 { padding: 1rem; }
        .gap-2 { gap: 0.5rem; }

        .flex {
            display: flex;
            align-items: center;
        }

        .flex-col { flex-direction: column; }
        .gap-1 { gap: 0.25rem; }
        .gap-2 { gap: 0.5rem; }

        @media (max-width: 768px) {
            .page-header {
                padding: 1.5rem 1rem;
            }

            .page-header h1 {
                font-size: 1.5rem;
            }

            .main-container {
                padding: 0 0.75rem;
            }

            nav .nav-links {
                flex-direction: column;
                gap: 1rem;
            }
        }
    </style>
</head>
```

### 2. HTML Body Structure

Use this general structure for all pages:

```html
<body>
    <!-- Navigation -->
    <nav aria-label="Main navigation">
        <div class="nav-container">
            <a href="index.html" class="logo">🎓 EduAI</a>
            <ul class="nav-links">
                <li><a href="index.html">Home</a></li>
                <li><a href="concept.html">Concept Coach</a></li>
                <li><a href="chat.html">Chat Assistant</a></li>
                <li><a href="planner.html">Study Planner</a></li>
            </ul>
        </div>
    </nav>

    <!-- Main Content -->
    <div class="main-container">
        <!-- Page Header Section -->
        <div class="page-header">
            <h1>[Page Title]</h1>
            <p>[Page Description]</p>
        </div>

        <!-- Page-Specific Content -->
        <main id="main-content" role="main">
            <!-- Use cards, forms, alerts from design system -->
        </main>
    </div>

    <!-- Scripts (at bottom) -->
    <script src="scripts/utils.js"></script>
    <script src="scripts/app.js"></script>
    <script src="scripts/[pagename].js"></script>
</body>
```

## Design System Components

### Card Component
```html
<div class="card">
    <div class="card-header">Section Title</div>
    <div class="card-body">
        <!-- Content goes here -->
    </div>
    <div class="card-footer">
        <button class="btn btn-primary">Action</button>
    </div>
</div>
```

### Form Group
```html
<div class="form-group">
    <label for="field-id">Field Label</label>
    <input 
        id="field-id"
        type="text" 
        class="form-control" 
        placeholder="Placeholder text"
        aria-label="Field description"
    >
</div>
```

### Alert Box
```html
<div class="alert alert-info">
    ℹ️ Information message here
</div>

<div class="alert alert-success">
    ✓ Success message here
</div>

<div class="alert alert-warning">
    ⚠️ Warning message here
</div>

<div class="alert alert-danger">
    ✗ Error message here
</div>
```

### Button Styles
```html
<button class="btn btn-primary">Primary Button</button>
<button class="btn btn-secondary">Secondary Button</button>
<button class="btn btn-success">Success Button</button>
<button class="btn btn-danger">Danger Button</button>
<button class="btn btn-primary" disabled>Disabled Button</button>
```

### Grid Layout
```html
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.5rem;">
    <div class="card">Card 1</div>
    <div class="card">Card 2</div>
    <div class="card">Card 3</div>
</div>
```

## JavaScript Module Template

Create a file like `scripts/concept.js`:

```javascript
/**
 * [Page Name] Module
 * Handles [page description] functionality
 */

class [PageName]Page {
    constructor() {
        this.init();
    }

    /**
     * Initialize page
     */
    init() {
        console.log('Initializing [PageName]Page...');

        this.setupEventListeners();
        this.loadData();
    }

    /**
     * Setup event listeners
     */
    setupEventListeners() {
        // Add click handlers, form submissions, etc
        const submitBtn = $('#submit-btn');
        if (submitBtn) {
            submitBtn.addEventListener('click', () => this.handleSubmit());
        }
    }

    /**
     * Load page data
     */
    async loadData() {
        try {
            const data = await app.callApi('/endpoint');
            this.renderContent(data);
        } catch (error) {
            console.error('Load error:', error);
            app.showError('Failed to load content');
        }
    }

    /**
     * Handle submit
     */
    async handleSubmit() {
        try {
            // Validate form
            const errors = validateRequired(['#field1', '#field2']);
            if (errors.length > 0) {
                showFormErrors(errors);
                return;
            }

            // Get form data
            const form = $('#my-form');
            const data = serializeForm(form);

            // Make API call
            const response = await app.callApi('/endpoint', {
                method: 'POST',
                body: JSON.stringify(data)
            });

            // Handle response
            app.showSuccess('Data saved successfully!');
        } catch (error) {
            console.error('Submit error:', error);
            app.showError('Failed to save data');
        }
    }

    /**
     * Render content
     */
    renderContent(data) {
        const container = $('#content-container');
        if (!container) return;

        container.innerHTML = `
            <div class="card animate-fadeInUp">
                <h2>${data.title}</h2>
                <p>${data.description}</p>
            </div>
        `;
    }
}

// ==========================================
// Initialize on page load
// ==========================================

let page = null;

document.addEventListener('DOMContentLoaded', () => {
    page = new [PageName]Page();
});

// Export for use
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { [PageName]Page };
}
```

## Update Strategy

### Phase 1: Structure (30 minutes)
1. Copy template HTML head section (CSS and meta tags)
2. Replace navigation with consistent version
3. Update main container and page header

### Phase 2: Content (1 hour)
1. Convert page content to use card components
2. Update forms to use form-group and form-control classes
3. Add alerts where needed

### Phase 3: Interactivity (1+ hours)
1. Create page-specific JavaScript module
2. Move inline event handlers to module methods
3. Integrate with app.js utilities
4. Add proper error handling

### Phase 4: Polish (30 minutes)
1. Add animations with animation classes
2. Test responsiveness on mobile
3. Verify accessibility (keyboard/screen reader)
4. Check for console errors

## Testing Checklist

For each updated page:

- [ ] Page loads without console errors
- [ ] Navigation links work correctly
- [ ] Forms submit successfully
- [ ] Buttons are clickable and functional
- [ ] Layout is responsive on mobile (< 768px)
- [ ] Colors and fonts look consistent
- [ ] Animations work smoothly
- [ ] API calls succeed (backend running)
- [ ] Error messages display properly
- [ ] Keyboard navigation works
- [ ] Page matches design system

## Common Issues & Solutions

**Issue: Styles not applying**
- Solution: Make sure meta viewport tag is in head
- Solution: Check CSS selector specificity
- Solution: Clear browser cache

**Issue: Buttons not working**
- Solution: Check that `id` attributes exist in HTML
- Solution: Verify JavaScript module is loaded
- Solution: Check console for JS errors

**Issue: API calls failing**
- Solution: Verify backend is running on localhost:8000
- Solution: Check Network tab in dev tools
- Solution: Verify endpoint path is correct

**Issue: Mobile layout broken**
- Solution: Add `meta name="viewport"` in head
- Solution: Use media queries at 768px breakpoint
- Solution: Test in mobile device simulator

## Estimated Timeline

- [ ] **Concept.html**: 1 hour
- [ ] **Planner.html**: 1-1.5 hours
- [ ] **Integrity.html**: 1 hour
- [ ] **Mastery.html**: 1-1.5 hours
- [ ] **Translator.html**: 1.5-2 hours (may need more JS)
- [ ] **Video.html**: 45 minutes
- [ ] **Testing**: 1 hour

**Total Estimate: 6-8 hours**

## Next Steps

1. **Start with concept.html** (simpler page)
2. **Follow template structure** carefully
3. **Test after each update**
4. **Create new page modules**
5. **Verify backend connectivity**
6. **Test on mobile devices**

Good luck! 🎓
