# Frontend Verification & Testing Guide

## Pre-Launch Checklist

Use this checklist to verify all systems are working correctly before launching.

## ✅ Backend Setup

- [ ] Python virtual environment activated
  ```bash
  cd D:\AMD\adaptive-edu-ai
  D:\AMD\.venv\Scripts\activate
  ```

- [ ] Backend dependencies installed
  ```bash
  pip install -r requirements_complete.txt
  ```

- [ ] `.env` file configured with Gemini API key
  ```
  GEMINI_API_KEY=AIzaSyAjj_2gUlGboRZfvDi9bERo4MDu5xtnME0
  ```

- [ ] Backend starts without errors
  ```bash
  python backend/main.py
  ```
  Expected output: `Uvicorn running on http://127.0.0.1:8000`

## ✅ Page Loading Tests

### Test Each Page Loads
```
http://localhost:8000/frontend/index.html     [ ] Loads OK
http://localhost:8000/frontend/chat.html      [ ] Loads OK
http://localhost:8000/frontend/concept.html   [ ] Loads OK
http://localhost:8000/frontend/planner.html   [ ] Loads OK
http://localhost:8000/frontend/integrity.html [ ] Loads OK
http://localhost:8000/frontend/mastery.html   [ ] Loads OK
http://localhost:8000/frontend/translator.html[ ] Loads OK
http://localhost:8000/frontend/video.html     [ ] Loads OK
```

### Console Errors Check
- [ ] Open DevTools (F12)
- [ ] Console tab should be empty (no red errors)
- [ ] No 404 errors for missing files
- [ ] No CORS errors

## ✅ Functionality Tests

### Home Page (index.html)
- [ ] Page title shows "Education AI"
- [ ] Topic dropdown populates with options
- [ ] Level dropdown shows: Beginner, Intermediate, Advanced
- [ ] Language dropdown shows: English, Spanish, French, etc.
- [ ] "Start Learning" button is clickable
- [ ] Form validation works (shows error when topic empty)
- [ ] "Reset" button clears form
- [ ] Gradient background displays correctly
- [ ] Feature cards are visible and animated
- [ ] Navigation bar is sticky

### Chat Page (chat.html)
- [ ] Chat interface appears
- [ ] Messages container is empty initially
- [ ] Input field is focused
- [ ] Send button (↩️) is clickable
- [ ] Clear button (🗑️) is clickable
- [ ] Typing indicator appears when sending

**Test Chat Functionality:**
1. Type: "Hello"
2. Click Send or press Enter
3. [ ] Message appears in chat as user message
4. [ ] Typing indicator shows
5. [ ] AI responds (requires backend running)
6. [ ] Message appears with timestamp
7. [ ] Chat scrolls to bottom
8. [ ] Messages persist on page reload

### Feature Tests
**Reset Form Test:**
- [ ] Click Reset button
- [ ] Form fields clear
- [ ] Success toast appears

**Clear Chat Test:**
- [ ] Send a message
- [ ] Click Clear button (🗑️)
- [ ] Confirmation modal appears
- [ ] Click "Clear All"
- [ ] Chat history clears
- [ ] Empty state message appears

## ✅ Design System Tests

### Color & Styling
- [ ] Primary color (indigo) appears in buttons/header
- [ ] Secondary color (pink) appears in accents
- [ ] White cards have subtle shadows
- [ ] Gradients are smooth and visible
- [ ] Text is readable (good contrast)

### Animations
- [ ] Page header fades in smoothly
- [ ] Cards zoom slightly on hover
- [ ] Messages fade in when sent
- [ ] Typing dots animate
- [ ] Buttons have hover effects

### Responsiveness
**Desktop (1200px+):**
- [ ] Full width layout
- [ ] All navigation visible
- [ ] Cards in grid layout

**Tablet (768-1200px):**
- [ ] Content still readable
- [ ] Navigation adapts
- [ ] Cards stack properly

**Mobile (<768px):**
- [ ] Content full width
- [ ] No horizontal scroll
- [ ] Touch targets large enough (44px minimum)
- [ ] Form inputs readable at mobile zoom
- [ ] Navigation collapses

### Mobile Testing
Open in mobile device or use DevTools mobile emulator:
- [ ] Tap buttons work correctly
- [ ] Forms are easy to use on touch
- [ ] Text doesn't require zooming
- [ ] Scrolling is smooth

## ✅ JavaScript Tests

### Console Commands Test
```javascript
// Test localStorage
storage.set('test', {data: 'value'});
storage.get('test');  // Should return object
storage.remove('test');

// Test API
app.callApi('/health').then(data => console.log(data));

// Test utilities
showToast('Test message', 'success');
showModal('Test', 'Modal content', [{label: 'OK'}]);
```

### Error Handling
- [ ] Invalid API call shows error toast
- [ ] Network error displays gracefully
- [ ] Missing form fields show validation errors
- [ ] 404 pages show appropriate message

## ✅ Browser Compatibility

| Browser | Version | Test | Result |
|---------|---------|------|--------|
| Chrome | Latest | [ ] | ✓/✗ |
| Firefox | Latest | [ ] | ✓/✗ |
| Safari | Latest | [ ] | ✓/✗ |
| Edge | Latest | [ ] | ✓/✗ |
| Mobile Chrome | Latest | [ ] | ✓/✗ |
| Mobile Safari | Latest | [ ] | ✓/✗ |

## ✅ Accessibility Tests

### Keyboard Navigation
- [ ] Tab key moves focus through elements
- [ ] Enter activates buttons
- [ ] Escape closes modals
- [ ] Shift+Tab goes backward
- [ ] Focus visible on all elements

### Screen Reader (Use NVDA or JAWS on Windows)
- [ ] Page structure announced correctly
- [ ] Buttons labeled properly
- [ ] Form labels associated with inputs
- [ ] Images have alt text (if any)
- [ ] ARIA labels present

### Color Contrast
- [ ] Text readable on all backgrounds
- [ ] Buttons clearly distinguishable
- [ ] Status indicators not color-only
- [ ] Use WebAIM contrast checker

**Check with:** https://webaim.org/resources/contrastchecker/

## ✅ API Integration Tests

### Endpoints Status
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test chat endpoint
curl -X POST http://localhost:8000/chat/ask \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello"}'

# Test concept endpoint
curl http://localhost:8000/concept/topics
```

| Endpoint | Method | Test | Response |
|----------|--------|------|----------|
| /health | GET | [ ] | 200 ✓/✗ |
| /chat/ask | POST | [ ] | 200 + response |
| /concept/topics | GET | [ ] | 200 + topics |
| /planner/start | POST | [ ] | 200 + plan |

### Response Format
- [ ] Responses are valid JSON
- [ ] Status codes correct (200, 400, 500)
- [ ] Error messages are clear
- [ ] Response times acceptable (< 3 seconds)

## ✅ Performance Tests

### Load Times
Use DevTools Performance tab:

| Page | Target | Actual | Status |
|------|--------|--------|--------|
| index.html | < 1s | __ | [ ] |
| chat.html | < 1s | __ | [ ] |
| concept.html | < 2s | __ | [ ] |
| API response | < 3s | __ | [ ] |

### Chrome DevTools Tests
1. Open page
2. Press F12 → Performance tab
3. Click record button
4. Click stop after 5 seconds
5. Check metrics:

- [ ] First Contentful Paint: < 1s
- [ ] Largest Contentful Paint: < 2.5s
- [ ] Cumulative Layout Shift: < 0.1
- [ ] Network requests: < 10 total

### File Sizes
- [ ] utils.js: < 15 KB
- [ ] app.js: < 5 KB
- [ ] chat.js: < 8 KB
- [ ] HTML files: < 50 KB each

## ✅ Data Persistence

### localStorage Tests
1. Open index.html
2. Set preferences: Topic=chat, Level=advanced, Language=es
3. Click "Start Learning" button
4. Go back to home page
5. [ ] Preferences are remembered

### Chat History
1. Send message: "Hello"
2. Wait for response
3. Refresh page (F5)
4. [ ] Message still appears
5. [ ] Typing indicator didn't persist

## ✅ Error Scenarios

Test each error scenario:

| Scenario | Expected Result | Status |
|----------|-----------------|--------|
| No internet | "Connection lost" message | [ ] |
| Invalid input | Validation error shown | [ ] |
| Backend down | "Connection refused" error | [ ] |
| Slow response | Loading indicator shows | [ ] |
| Malformed JSON | "Parse error" message | [ ] |

### Test Steps
1. Disconnect internet
2. Open chat page
3. Try to send message
4. [ ] Error appears, app recovers
5. Reconnect internet
6. [ ] Connection restored message

## ✅ Security Tests

- [ ] Form inputs escaped (no XSS)
- [ ] API calls use HTTPS (in production)
- [ ] No sensitive data in localStorage
- [ ] API key not exposed in client code
- [ ] CORS properly configured

### Manual XSS Test
1. In chat input, type: `<script>alert('XSS')</script>`
2. Send message
3. [ ] Message appears as text, no alert popup

## ✅ Documentation Verification

- [ ] FRONTEND_ARCHITECTURE.md accurate
- [ ] PAGES_UPDATE_GUIDE.md helpful
- [ ] Code comments present
- [ ] README links working
- [ ] Examples execute correctly

## ✅ Cross-Page Navigation

- [ ] Home page links work correctly
- [ ] Navigation bar consistent
- [ ] Back button works
- [ ] Query parameters preserved
- [ ] Page state maintained
- [ ] Can navigate between all pages

```
index.html
  ↓ Home link on all pages
  ↓ Topic selection works
chat.html
  ↓ Chat link works
  ↓ Navigation visible
concept.html
  ↓ All links accessible
```

## ✅ Mobile Emulation

### DevTools Mobile Emulation
1. Press F12
2. Click device icon (top-left)
3. Select "iPhone 12"
4. Test each page

- [ ] Touch interactions work
- [ ] Text readable without zoom
- [ ] Buttons easily tappable
- [ ] Input fields accessible
- [ ] Scrolling smooth

### Specific Devices to Test
- [ ] iPhone 12/13 (iOS 15+)
- [ ] Samsung Galaxy S21 (Android 12+)
- [ ] iPad (landscape/portrait)
- [ ] Tablet 7" and 10"

## ✅ Print Style Tests

1. Open a page
2. Press Ctrl+P (or Cmd+P)
3. [ ] Layout looks reasonable
4. [ ] No unnecessary buttons visible
5. [ ] Text is readable
6. [ ] Can print without errors

## ✅ Final Checklist

Before considering launch complete:

- [ ] All pages load without errors
- [ ] Chat works end-to-end with backend
- [ ] Forms validate and submit correctly
- [ ] Responsive on mobile < 768px
- [ ] Animations smooth (60fps)
- [ ] Performance satisfactory (< 3s load)
- [ ] No console errors (F12)
- [ ] Navigation working throughout
- [ ] API integration confirmed
- [ ] Data persistence verified
- [ ] Accessibility basics met
- [ ] Documentation complete
- [ ] Error handling graceful
- [ ] Mobile testing passed
- [ ] Security reviewed

## Test Results Summary

Create test report:

```
FRONTEND VERIFICATION REPORT
Date: [YYYY-MM-DD]
Tester: [Name]

PAGES TESTED:
✓ index.html
✓ chat.html
✓ concept.html
- planner.html
- integrity.html
- mastery.html
- translator.html
- video.html

CRITICAL ISSUES: 0
WARNINGS: 0
NOTES: All tests passed

Signed: ________________ Date: __________
```

## When Tests Fail

### For Console Errors
1. Open DevTools (F12)
2. Read error message carefully
3. Check file paths in Network tab
4. Try clearing cache (Ctrl+Shift+Delete)
5. Try hard refresh (Ctrl+Shift+R)

### For API Errors
1. Check backend is running
2. Check backend console for errors
3. Verify API endpoint path
4. Test endpoint with curl
5. Check response format

### For Layout Issues
1. Check responsive breakpoint
2. Test on actual device
3. Verify CSS classes applied
4. Check for CSS conflicts
5. Use inspector to debug

## Performance Troubleshooting

### Slow Page Load
- [ ] Check Network tab (F12)
- [ ] Identify slowest resource
- [ ] Verify images optimized
- [ ] Check for render blocking JS
- [ ] Use Chrome Performance tab

### Slow API Response
- [ ] Check backend response time
- [ ] Look for N+1 queries
- [ ] Check database indices
- [ ] Monitor server resources
- [ ] Add caching if needed

## Creating Test Evidence

Document your testing:

1. **Screenshots**: Before/after of pages
2. **Console logs**: No errors shown
3. **Performance metrics**: Load times
4. **Mobile screenshots**: Responsive view
5. **Browser matrix**: All tested

## Getting Help

If tests fail:
1. Check browser console (F12)
2. Review FRONTEND_ARCHITECTURE.md
3. Check PAGES_UPDATE_GUIDE.md
4. Look for similar issues
5. Test in different browser

---

**Estimated Testing Time: 2-3 hours**

Print this checklist and check off items as you verify them. Save completed checklist for records.
